"""Exercise the released HTTPS and offline app, including its mode-specific storage."""
import contextlib,functools,io,json,os,re,ssl,subprocess,tempfile,threading
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright
from pypdf import PdfReader
from browser_helpers import act,backup,choose,launch,open_page,qid,restore
import build_discovery as site
import build_questionnaire as build

ROOT=Path(__file__).resolve().parents[2]
manifest=json.loads((ROOT/'MH_Public_version/manifest.json').read_text())
artifact=ROOT/'MH_Public_version'/next(f['name'] for f in manifest['files'] if f['name'].endswith('.html'))
data=json.loads(re.search(r'<script id="questionnaire-data" type="application/json">(.*?)</script>',artifact.read_text(),re.S).group(1))
by_id={q['id']:q for g in data['groups'] for q in g['questions']}
visit_release=tuple(map(int,manifest['version'].split('-')[0].split('.')))>=(0,2,30)
immediate_release=tuple(map(int,manifest['version'].split('-')[0].split('.')))>=(0,2,34)
hosted_origin='https://questionnaire.paegle.dev'
guided_key='paegle-questionnaire-guided-progress-v1'
legacy_key='paegle-questionnaire-progress-v1'

def observer_report(page,locale):
 """A disclosure about an older event must stay in the observer report only."""
 assert page.locator('#guided-app').is_hidden()
 assert not page.locator('[data-act="start"],#optionalS02,#restore').count()
 page.select_option('#observe select.lang',locale)
 act(page,'other')
 page.locator('#observe').evaluate("""(root,immediate)=>{
  const get=s=>root.querySelector(s), seen=new Set();
  const choices={relation:'friend',gender:'unknown',contact:'weekly',attempt:'seen',
   '@attempt':'older',recentAttempt:'absent',active:'refuse',passive:'skip',
   duration:'long',frequency:'once',settings:'online',impact:'unsure',example:'report'};
  while(get('[data-question]')){
   const k=get('[data-question]').dataset.question;
   if(seen.has(k))throw Error('Repeated question '+k);
   seen.add(k);
   if(k==='age'){get('input').value='30';choices.age='next'}
   if(k==='example'){get('textarea').value='SYNTHETIC_OBSERVER'}
   const answer=get('[data-act="'+(choices[k]||'absent')+'"]');
   answer.click();
   if(immediate&&k==='attempt'){
    const popup=document.querySelector('#visit-safety[open]');
    const tr=JSON.parse(document.getElementById('questionnaire-data').textContent).observer.strings[document.documentElement.lang];
    if(!popup||popup.querySelector('#visit-action').textContent!==tr.warningObserver||
       !answer.isConnected||get('article'))throw Error('Missing immediate observer notice');
    popup.querySelector('#visit-close').click();
   }
   if(answer.matches('button.choice') && answer.isConnected)get('[data-act=next]').click();
  }
  if(seen.has('school')||seen.has('babyeat'))throw Error('Age routing');
 }""",immediate_release)
 report=page.locator('#observe article')
 strings=page.locator('#questionnaire-data').evaluate('(s,l)=>JSON.parse(s.textContent).observer.strings[l]',locale)
 assert strings['source'] in report.inner_text() and strings['pastHelp'] in report.inner_text()
 assert strings['emergency'] not in report.inner_text()
 assert report.locator('[data-entry=attempt] dd').all_text_contents()==[strings['seen'],strings['older']]
 assert report.locator('[data-entry=active] dd').inner_text()==strings['refuse']
 assert not report.locator('[data-entry=passive]').count()
 assert report.locator('[data-entry=example] dd').inner_text()=='SYNTHETIC_OBSERVER'
 for width in (320,390,1280):
  page.set_viewport_size({'width':width,'height':844})
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(locale,width)
 pdf=PdfReader(io.BytesIO(page.pdf(format='A4')))
 printed='\n'.join(p.extract_text() or '' for p in pdf.pages)
 assert 'SYNTHETIC_OBSERVER' in printed
 if immediate_release:
  assert not page.locator('#visit-safety[open]').count()
  assert strings['warningTitle'] not in report.inner_text() and strings['warningTitle'] not in printed
 elif tuple(map(int,manifest['version'].split('-')[0].split('.')))>=(0,2,33):
  popup=page.locator('#visit-safety[open]')
  assert popup.is_visible() and popup.locator('h2').inner_text()==strings['warningTitle']
  assert popup.locator('#visit-action').inner_text()==strings['warningObserver']
  assert strings['warningTitle'] not in report.inner_text() and strings['warningTitle'] not in printed
  popup.locator('button').click()
  assert not popup.count()
 act(page,'reset');act(page,'yesClear')
 assert not page.locator('#observe article').count()

def start_self(page,save):
 act(page,'me')
 guided=page.locator('#guided-app')
 assert guided.is_visible() and page.locator('#observe').is_hidden()
 assert 'SYNTHETIC_OBSERVER' not in guided.text_content()
 assert guided.locator('#guided-toggle-save').is_visible()==save
 guided.locator('section .primary').click()
 guided.locator('[data-step=M06_01] input[value=E]').check()
 if immediate_release:
  popup=page.locator('#visit-safety[open]')
  assert popup.is_visible() and guided.locator('[data-step=M06_01]').is_visible()
  popup.locator('#visit-close').click()
 guided.locator('section .primary').click()
 for locale in data['ui']:
  page.select_option('[data-guided-language]',locale)
  assert guided.locator('[data-step]').get_attribute('data-step')=='M06_02'

def check_visit_storage(browser,path):
 """Test file isolation and a simulated production origin without contacting it."""
 for saved in (False,True):
  ctx=browser.new_context(offline=not saved,service_workers='block')
  page=ctx.new_page();requests=[];errors=[]
  page.set_default_timeout(6000)
  page.on('request',lambda r:requests.append((r.method,r.url)))
  page.on('pageerror',lambda e:errors.append(str(e)))
  url=hosted_origin+'/questionnaire/'
  if saved:
   ctx.route('**/*',lambda r:r.fulfill(body=path.read_bytes(),content_type='text/html; charset=utf-8')
             if r.request.url==url and r.request.is_navigation_request() else r.abort())
   page.goto(url)
   page.evaluate("(k)=>localStorage.setItem(k,'legacy-fixture')",legacy_key)
  elif os.getenv('QUESTIONNAIRE_LOAD_MODE','file')=='memory':
   page.set_content(path.read_text(encoding='utf-8'))
  else:
   page.goto(path.as_uri())
  start_self(page,saved)
  if saved:
   stored=page.evaluate('k=>localStorage.getItem(k)',guided_key)
   assert json.loads(stored)['answers']['M06_01']['thoughtHistory']=='past-only'
   page.reload()
   observer_report(page,'uk')
   assert page.evaluate('k=>localStorage.getItem(k)',guided_key)==stored
   act(page,'me')
   page.locator('#guided-resume').click()
   assert page.locator('#guided-app [data-step]').get_attribute('data-step')=='M06_02'
   page.once('dialog',lambda d:d.accept())
   page.locator('#guided-toggle-save').click()
   assert page.evaluate('k=>localStorage.getItem(k)',guided_key) is None
   assert page.evaluate('k=>localStorage.getItem(k)',legacy_key)=='legacy-fixture'
   assert requests==[('GET',url),('GET',url)],requests
   # Returning visitor disabled saving in the previous release.
   page.evaluate("""()=>{
    localStorage.removeItem("paegle-questionnaire-guided-autosave-v1");
    localStorage.setItem("paegle-questionnaire-autosave-v1","off");
   }""")
   page.reload()
   start_self(page,True)
   assert page.evaluate('k=>localStorage.getItem(k)',guided_key) is None
   page.locator('#guided-toggle-save').click()
   assert page.evaluate('k=>localStorage.getItem(k)',guided_key)
   assert page.evaluate("localStorage.getItem('paegle-questionnaire-autosave-v1')")=='off'
   assert page.evaluate('k=>localStorage.getItem(k)',legacy_key)=='legacy-fixture'
   page.reload()
   act(page,'me')
   assert page.locator('#guided-resume').is_visible()
   assert requests==[('GET',url)]*4,requests
  else:
   if page.url.startswith('file:'):
    assert page.evaluate('localStorage.length+sessionStorage.length')==0
    page.reload()
   else:
    page.set_content(path.read_text(encoding='utf-8'))
   observer_report(page,'en')
   if page.url.startswith('file:'):
    assert page.evaluate('localStorage.length+sessionStorage.length')==0
   assert all(url.startswith('file:') for _,url in requests),requests
  assert not errors,errors
  ctx.close()

@contextlib.contextmanager
def origin(tmp):
 live=os.getenv('QUESTIONNAIRE_HOSTED_BASE_URL')
 if live:
  yield live.rstrip('/')+'/'
  return
 webroot=Path(tmp)/'web';webroot.mkdir()
 class QuietHandler(SimpleHTTPRequestHandler):
  def log_message(self,*args):pass
 server=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(QuietHandler,directory=str(webroot)))
 cert,key=Path(tmp)/'cert.pem',Path(tmp)/'key.pem'
 subprocess.run(['openssl','req','-x509','-newkey','rsa:2048','-nodes','-keyout',str(key),'-out',str(cert),'-days','1','-subj','/CN=localhost'],check=True,capture_output=True)
 secure=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER);secure.load_cert_chain(cert,key)
 server.socket=secure.wrap_socket(server.socket,server_side=True)
 base=f'https://127.0.0.1:{server.server_port}/project/'
 # CI stages previews before Drive delivery; only the deployment workflow enables its guard.
 site.build(base,webroot/'project')
 thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
 try:yield base
 finally:server.shutdown();server.server_close();thread.join()

with tempfile.TemporaryDirectory() as tmp,origin(tmp) as base,sync_playwright() as pw:
 browser=launch(pw)
 # Check the new package path even while the previously distributed pair is tracked.
 visit_path=artifact
 if not visit_release:
  visit_path=Path(tmp)/'visit.html'
  visit_path.write_text(build.build_visit_html(),encoding='utf-8')
 check_visit_storage(browser,visit_path)
 for landing_locale,path in [('en',''),('lv','lv/'),('ru','ru/')]:
  context=browser.new_context(ignore_https_errors=True,accept_downloads=True,viewport={'width':390,'height':844})
  page=context.new_page();requests=[];errors=[]
  page.on('request',lambda r:requests.append((r.url,r.method,r.post_data)))
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.on('dialog',lambda d:d.accept())
  response=page.goto(base+path);assert response.status==200
  for width in (320,390,1280):
   page.set_viewport_size({'width':width,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(landing_locale,width,page.evaluate('({scroll:document.documentElement.scrollWidth,width:innerWidth,overflow:[...document.querySelectorAll("h1,h2,h3,a")].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>({text:e.innerText,client:e.clientWidth,scroll:e.scrollWidth}))})'))
  # A wider system-font fallback must not push translated headings outside their cards.
  page.set_viewport_size({'width':320,'height':844})
  fallback=page.add_style_tag(content=':root { font-family: "DejaVu Sans", sans-serif !important; }')
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth && [...document.querySelectorAll("h1,h2,h3")].every(e=>e.scrollWidth<=e.clientWidth+1)'),('fallback font heading overflow',landing_locale)
  fallback.evaluate('node=>node.remove()')
  folder='https://drive.google.com/drive/folders/1BUlc5W7tRw06JOUE250wCuTe-1ick9xb'
  assert page.locator(f'a[href="{folder}"]').count()==1
  with page.expect_response(lambda r:r.url==base+'questionnaire/' and r.request.is_navigation_request()) as loaded:
   page.locator('[data-open-questionnaire]').click()
  page.wait_for_selector('#observe [data-act="other"]' if visit_release else '[data-act="start"]')
  assert page.url==base+'questionnaire/'
  # Inspect the response that actually launched the app; do not make a second client request.
  response=loaded.value;assert response.status==200
  assert response.headers['content-type'].startswith('text/html')
  assert response.body()==artifact.read_bytes()
  baseline_requests=len(requests)
  if visit_release:
   observer_report(page,landing_locale)
   assert page.evaluate('localStorage.length+sessionStorage.length')==0
   start_self(page,page.evaluate('location.origin')==hosted_origin)
   if page.evaluate('location.origin')!=hosted_origin:
    assert page.evaluate('localStorage.length+sessionStorage.length')==0
   assert len(requests)==baseline_requests,'Observer and self answers must make no HTTP request'
   assert all(method=='GET' and body is None and urlsplit(url).netloc==urlsplit(base).netloc for url,method,body in requests)
   assert not errors,errors
   context.close()
   continue
  page.select_option('#language','en');act(page,'start')
  page.locator('#optionalS02').check();act(page,'confirm');assert qid(page)=='M02_01'
  choose(page,'B');saved=backup(page);assert saved['answers']['M02_01']['codes']==['B']
  # Hosted -> offline -> hosted round trip using the actual exported file format.
  offline,offline_errors,offline_network=open_page(browser,artifact)
  restore(offline,saved);assert backup(offline)['answers']==saved['answers']
  assert qid(offline)=='M02_02';choose(offline,'A');saved=backup(offline)
  restore(page,saved);assert backup(page)['answers']==saved['answers']
  for locale in data['ui']:
   page.select_option('#language',locale)
   assert backup(page)['answers']==saved['answers']
  page.select_option('#language','en')
  # Synthetic context verifies medicine notes and No/uncertain/refusal report preservation.
  for question_id,code in [('M06_01','A'),('M06_02','C'),('M06_23','D')]:
   saved['answers'][question_id]={'kind':'choice','codes':[code],'status':by_id[question_id]['answerStatus'][code],'savedAt':'2026-11-15T12:00:00Z'}
  medicine={k:'' for k in data['ui']['en']['medicine']['fields']}
  medicine.update(name='SYNTHETIC_HOSTED_MEDICINE',status='past',effects='SYNTHETIC notes only')
  saved['answers']['M14_02']={'kind':'medicine','records':[medicine],'discussion':'SYNTHETIC discussion only','status':'answered','savedAt':'2026-11-15T12:00:00Z'}
  saved['selected']=['S01','S02','S04'];saved['lang']='en'
  restore(page,saved)
  act(page,'results');act(page,'doctor')
  for width in (320,390,1280):
   page.set_viewport_size({'width':width,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(landing_locale,width,page.evaluate('({scroll:document.documentElement.scrollWidth,width:innerWidth,overflow:[...document.querySelectorAll("h1,h2,h3,a")].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>({text:e.innerText,client:e.clientWidth,scroll:e.scrollWidth}))})'))
  report=page.locator('.report-preview').inner_text();assert 'SYNTHETIC_HOSTED_MEDICINE' in report
  for question_id,code in [('M06_01','A'),('M06_02','C'),('M06_23','D')]:
   assert by_id[question_id]['translations']['en']['choices'][code] in report
  pdf=PdfReader(io.BytesIO(page.pdf(format='A4')))
  assert 'SYNTHETIC_HOSTED_MEDICINE' in '\n'.join(p.extract_text() or '' for p in pdf.pages)
  act(page,'shareQuestionnaire');invitation=page.locator('#questionnaire-share-copy').input_value()
  assert 'SYNTHETIC' not in invitation
  # This parity test opens the published artifact, not the current source build.
  expected_link = ('https://janisp123.github.io/mental-health-questionnaire/'
                   if manifest['version'] == '0.2.23-review+full-bank'
                   else 'https://questionnaire.paegle.dev/')
  assert expected_link in invitation
  assert len(requests)==baseline_requests,'Answers/report/sharing must make no HTTP request'
  assert all(method=='GET' and body is None and urlsplit(url).netloc==urlsplit(base).netloc for url,method,body in requests)
  assert not errors and not offline_errors and not offline_network,(errors,offline_errors,offline_network)
  offline.close();context.close()
 browser.close()
print('PASS: HTTPS launch from all landing locales, exact release bytes, isolated browser saves on intercepted origin, responsive report/PDF and no answer transmission. Offline load mode: '+os.getenv('QUESTIONNAIRE_LOAD_MODE','file'))
