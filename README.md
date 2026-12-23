# Visit Preparation Tool

**[Open questionnaire in your browser](https://questionnaire.paegle.dev/questionnaire/)**

Choose **About myself** to answer the short adult questionnaire or **About someone else** to record words and actions you observed. Questions adapt to the reported age and earlier answers. You can skip any question.

This free multilanguage tool helps you prepare notes for an appointment. The adult question bank contains over 700 questions in more than 10 sections. The tool gives no diagnosis or risk score and cannot rule out danger. No one monitors your responses.

**v0.2.34** shows a private reminder as soon as you select certain answers about safety. Auto-continue waits until you dismiss it. **Close** dismisses this reminder. **Don’t show again this session** hides further popups until you start a new questionnaire or reload. Safety guidance stays visible on screen. It uses selected answers only. It does not interpret typed notes or send an alert. If anyone is in immediate danger, contact local emergency services now. Do not wait to finish.

Email, copy, PDF and print include the answers, their source and relevant timing. A short label identifies a partial report. Instructions, warnings and website links stay on screen. Both options become available once there is an answer to share.

- **Send to…** opens your email app with the answers. Choose the recipient and review the draft before sending. If the draft is missing or incomplete, expand the full text below the buttons and copy it into your email.
- **Save PDF or print** opens the print dialog. Choose **Save as PDF** if your device offers it, or select a printer.

Dark mode and optional auto-continue are next to the language selector. Auto-continue shows a single answer for one second before moving on. Multiple selections and typed answers still need confirmation. The website remembers both settings in this browser.

Use **Skip to the end and prepare report** below **Skip** to see a partial report. Choose **Continue answering** to return to the same question. The [delivery record](docs/WORK_CHECKPOINT.md) tracks download and website availability separately.

[![Multilanguage checks](https://github.com/janisp123/mental-health-questionnaire/actions/workflows/questionnaire-checks.yml/badge.svg?branch=main)](https://github.com/janisp123/mental-health-questionnaire/actions/workflows/questionnaire-checks.yml)

## Download and open

**[Download from Google Drive](https://drive.google.com/drive/folders/1BUlc5W7tRw06JOUE250wCuTe-1ick9xb)**

1. In the Drive folder, choose **Download** for the file ending in **`.html`**. The Drive preview and GitHub source viewer do not run the questionnaire.
2. Open the downloaded HTML file in a browser. On a phone, find it in **Files → Downloads** and use **Open with → browser** if offered.
3. Choose your language and who you want to describe. Finish in one sitting when using the downloaded file.

The same Drive folder contains the **`.pdf`** guide. Download it there and open it in a PDF viewer.

If the HTML appears as code, it is open in a source/text viewer. Choose a browser instead. If your phone offers no browser for local HTML files, use a desktop browser; physical-phone compatibility testing remains pending.

The website does not collect your answers. Using **Send to…** shares the report with your email app, which may save a draft. The hosted adult questionnaire can save progress on the same device. You can turn this off or delete the saved answers. Observer notes and offline answers are cleared on reload. Keep drafts and copies private.

![Visit Preparation Tool showing both options in English](docs/images/questionnaire-current.png)

## What you can do

- Switch between Latvian, English, Russian and Ukrainian.
- Choose whether to answer optional follow-ups.
- Record observations about a child or adult without guessing what they are thinking.
- Review your answers before sharing or printing a report. A deliberate refusal appears in the report. Blank, skipped and unasked questions are left out.

Earlier progress files belong to the previous version. Use your original copy to open them. The new form leaves earlier browser saves untouched and respects your previous autosave opt-out. To remove all local saves for this website, clear the site’s data in your browser settings. This also removes current progress.

Landing page languages: [English](https://questionnaire.paegle.dev/) · [Latviešu](https://questionnaire.paegle.dev/lv/) · [Русский](https://questionnaire.paegle.dev/ru/).

## Questions about depression before an appointment

If you are looking for a free offline questionnaire to help describe low mood before seeing a psychiatrist or therapist, this tool includes questions about mood, interest, sleep, energy, concentration and daily-life impact. At the end, you can print your summary or save it as a PDF from the browser.

It is an appointment-preparation aid, **not a validated depression screening test**. It does not diagnose depression, calculate a depression score or rule out a condition. Its diagnostic accuracy has not been established. You can seek professional help without completing it.

**[Read the public questionnaire overview](https://questionnaire.paegle.dev/)** for depression-related appointment questions, download instructions and privacy details. [Publication/indexing instructions](docs/discovery-preview/LAUNCH.md) record the hosting and search-verification limits.

## Technical overview

| Area | Technologies and approach |
|---|---|
| Application | Plain HTML, CSS and JavaScript; focused screens, state transitions and report renderers. |
| Content and languages | JSON question data and validated translation packs, with stable question IDs and answer codes. |
| Build and packaging | Python, ReportLab, embedded fonts and checksum manifests; one self-contained offline HTML plus a PDF guide and ZIP. |
| Verification | JavaScript component tests, Python source/package checks, Playwright/Chromium browser journeys and responsive layout sweeps. |
| Delivery | GitHub Actions, short-lived branches/PRs, versioned review snapshots and readback-verified Drive updates. |

The technical work addresses three practical problems: keeping sensitive answers on the user's device, maintaining consistent question/answer identity across languages, and preserving older progress files while the interface evolves. Separate answer and feedback reports help keep reviewer comments out of the clinician document. Repeatable packaging and current-source verification help prevent distributing stale files.

## About this project

I'm [Janis](https://github.com/janisp123), and I'm curious about AI and what I can make with it. I shape the idea, decide what to work on, review generated results and test changes. ChatGPT and Codex help generate and revise the code, tooling, tests and documentation.

The [source history](https://github.com/janisp123/mental-health-questionnaire/commits/main/) and [module contracts](docs/FEATURE_DEVELOPMENT.md) show how the project has developed. Automated checks help catch technical problems; human language and clinical review and physical-device testing remain separate requirements.

Another experiment: [Language Learning App](https://github.com/janisp123/language-learning-app), a separate project for everyday vocabulary and pronunciation.

## Source and package records

- [Browse the application source](src/app/)
- [Current package files, source revision and checksums](MH_Public_version/manifest.json)

## Development

`main` is the only active product source. Create short-lived branches from main. Older develop/candidate branches and [archived packages](archive/three-language/v0.2.0/README.md) are historical. Legacy `downloads/` paths remain for existing links.

```sh
python -m pip install -r tools/review-requirements.txt playwright
python -m playwright install chromium
python tools/run_checks.py
python tools/build_review_package.py --output-dir dist/review-0.2.30
python tools/verify_review_package.py dist/review-0.2.30 --with-zip
```

The package builder uses the two-option visit tool. The legacy Full builder remains available for compatibility tests. Package destinations are never overwritten. CI runs the same checks on PRs to main and on main, then uploads the matching multilanguage package.

Read [feature/module contracts](docs/FEATURE_DEVELOPMENT.md), [architecture](docs/QUESTIONNAIRE_ARCHITECTURE.md), [release policy](docs/RELEASE_POLICY.md) and [current checkpoint](docs/WORK_CHECKPOINT.md) before working. For a managed browser that blocks file navigation, explicitly use `--load-mode memory` and record that limitation.

## Review and contribution

This hobby project is for organising observations and questions ahead of an appointment. Automated checks cover software behaviour. They establish no diagnostic accuracy. Translations and physical device compatibility have not been independently verified.

Use synthetic data in public issues/tests; never post patient answers or recovery files. Project feedback: janis@paegle.dev. See [contribution guidance](CONTRIBUTING.md) and the [future-ideas parking lot](docs/FUTURE_IDEAS.md), which is not an approved feature roadmap.

## Developer coordination

Agent entrypoint: [AGENTS.md](AGENTS.md). Active tasks: [TD list](docs/TD_LIST.md). See the [shared agent protocol](docs/AGENT_PROTOCOL.md), [current checkpoint](docs/WORK_CHECKPOINT.md), [decision log](docs/DECISIONS.md) and [new-project setup](docs/NEW_PROJECT_SETUP.md). These files describe development, not the questionnaire's medical purpose.
