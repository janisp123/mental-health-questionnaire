# Search indexing and discovery

Checked 23 December 2026 against [the production deployment](https://github.com/janisp123/mental-health-questionnaire/actions/runs/51307540772). **The three pages are reachable. Search indexing and AI citations are still unconfirmed.**

| Public landing page | HTTP | Canonical declared by the page |
| --- | --- | --- |
| [English](https://questionnaire.paegle.dev/) | 200 | https://questionnaire.paegle.dev/ |
| [Latviešu](https://questionnaire.paegle.dev/lv/) | 200 | https://questionnaire.paegle.dev/lv/ |
| [Русский](https://questionnaire.paegle.dev/ru/) | 200 | https://questionnaire.paegle.dev/ru/ |

Direct HTTPS reads of these pages and the [sitemap](https://questionnaire.paegle.dev/sitemap.xml) matched the deployment artifact byte for byte. All three pages link to each other in English, Latvian and Russian, set English as the default, and offer one link to the same Drive folder. The sitemap lists exactly these three landing pages. No robots meta tag or X-Robots-Tag was present. The origin’s [robots.txt](https://questionnaire.paegle.dev/robots.txt) returned 404. These checks cover what the website serves. A search engine may select a different canonical or omit a URL.

The [questionnaire](https://questionnaire.paegle.dev/questionnaire/) itself also supports Ukrainian. There is no separate Ukrainian landing page in this sitemap.

## What public search returned

The [query record](../review/checks/2026-12-23-search-discovery.json) includes the exact prompts, counts, sample result URLs and page hashes. The public web search available in ChatGPT returned no project links in the following samples.

| Query type | English | Latvian | Russian |
| --- | ---: | ---: | ---: |
| Appointment preparation, depression and anxiety keywords | 0 of 10 | 0 of 6 | 0 of 10 |
| Conversational requests for an offline appointment tool | 0 of 4 | 0 of 3 | 0 of 4 |

Three site-restricted searches and one quoted domain and title search also returned no results. The absence of a match in this small sample cannot establish non-indexing. Direct Google and Bing results were unavailable to the search tool. No verified crawler visit, search ranking, generated recommendation or AI citation was established.

## Remaining verification

1. In [Google Search Console](https://search.google.com/search-console/) and [Bing Webmaster Tools](https://www.bing.com/webmasters/), use an authorized property covering **https://questionnaire.paegle.dev/**. The historical GitHub Pages property is a different host.
2. Inspect each URL in the table. Record the date, indexed status, selected canonical and any reported issue for each engine. Leave unavailable fields unknown. Keep account details and access credentials private.
3. If indexing is confirmed, repeat the recorded queries in each language. Record actual project links and any citation shown in a generated answer separately. A direct visit to a known URL does not demonstrate discovery.

No ownership, sitemap, indexing or bot-policy changes were made. [Earlier checks from November](../review/checks/2026-11-14-search-indexing.json) describe the previous hostname.
