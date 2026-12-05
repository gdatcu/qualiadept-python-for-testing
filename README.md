# QualiAdept – Python for Test Automation · Final Framework

The portfolio project of the **Python for Test Automation** course (QualiAdept, 10 sessions):
a complete test automation framework in Python with **unit**, **API** and **UI** tests,
the **Page Object Model**, **Selene**, **Allure** reports and **GitHub Actions** CI.

| Level | Application under test | Tools |
|---|---|---|
| Unit | the framework's own logic (parsers, validators, config, auth, page model) | pytest |
| API | [Simple Books API](https://simple-books-api.click), real or simulated (`--api-mode`) | requests, jsonschema |
| UI | [OrangeHRM demo](https://opensource-demo.orangehrmlive.com) (Admin / admin123) | Selene 2, Selenium 4 |
| Reports | all levels | allure-pytest 2.16, Allure Report 3 |
| CI | all levels | GitHub Actions (headless Chrome) |

## 1. Setup

Requirements: **Python 3.10+** (3.12 recommended), **Google Chrome**, and, only for the HTML report, **Node.js 20+**.

```bash
git clone https://github.com/<your-user>/qualiadept-python-for-testing.git
cd qualiadept-python-for-testing
python -m venv .venv
.venv\Scripts\activate            # Windows
source .venv/bin/activate         # macOS / Linux
pip install -r requirements.txt
```

Selenium Manager downloads the right `chromedriver` automatically; nothing else to install.
Selene 2 is a release candidate, so it is pinned exactly (`selene==2.0.0rc10`).

## 2. Running the tests

```bash
pytest -m unit -q                 # unit tests: no browser, no network, a few seconds
pytest -m api -q                  # API tests on a simulated Simple Books API (no network, default)
pytest -m api --api-mode live -q  # the same tests on the real https://simple-books-api.click
pytest -m ui -q                   # UI tests on the OrangeHRM demo (headless Chrome)
pytest -m smoke -q                # the minimal set
pytest -m "ui and smoke" -v       # combine markers
pytest -k login -v                # select by name
pytest --env dev -m unit          # Session 6: choose config/dev.json (default: staging)
```

The level markers (`unit`, `api`, `ui`) are added **automatically** from the folder
(`tests/unit`, `tests/api`, `tests/ui`) by a hook in `conftest.py`, so every test belongs to a level.

To **watch the browser** locally, turn headless mode off:

```bash
set HEADLESS=false                # Windows (cmd)      ·  $env:HEADLESS="false"  in PowerShell
export HEADLESS=false             # macOS / Linux
pytest -m ui -k login -v
```

| Environment variable | Default | Meaning |
|---|---|---|
| `HRM_BASE_URL` | `https://opensource-demo.orangehrmlive.com` | OrangeHRM address |
| `HRM_USER` / `HRM_PASS` | `Admin` / `admin123` | demo credentials (use GitHub secrets for a real environment) |
| `HEADLESS` | `true` | `false` opens a visible Chrome window |
| `UI_TIMEOUT` | `8` | seconds Selene waits for every condition |
| `QA_API_TOKEN` | – | optional Simple Books token; otherwise a new API client is registered once per run |
| `QA_ENV` | `staging` | Session 6 environment (`dev`, `staging`, `prod`) |

## 3. Allure reports

```bash
pytest --alluredir=allure-results            # 1. collect the raw results (JSON)
npx --yes allure generate ./allure-results   # 2. build the HTML report into ./allure-report
npx --yes allure open                        # 3. open it in the browser
```

* Every Page Object method is an Allure **step** (`@allure.step`), so a UI test reads like a manual test case.
* When a UI test fails, `conftest.py` attaches the **screenshot**, the **page HTML** and the **URL** (Selenium tests also keep them in `artifacts/`).
* `environment.properties` (URL, browser, Python version) is written automatically at the end of the run.
* Allure Report 3 is an npm package; the older Allure 2 command line (Java) reads the same `allure-results`.

## 4. Continuous integration (GitHub Actions)

`.github/workflows/tests.yml` runs on every push to `main`, on pull requests, manually and Monday–Friday at 05:00 UTC:

1. **unit-api**: unit and API tests;
2. **ui**: UI tests in headless Chrome (only if the first job passed);
3. **report**: always runs, merges all `allure-results-*` artifacts and publishes the `allure-report` artifact.

Security: `permissions: contents: read`, secrets only through `${{ secrets.* }}`, pinned Python dependencies.
For a real environment add the repository secrets `HRM_USER` and `HRM_PASS`.
Status badge for this README:
`![tests](https://github.com/<your-user>/qualiadept-python-for-testing/actions/workflows/tests.yml/badge.svg)`

## 5. Project structure

```
qualiadept-python-for-testing/
├── src/
│   ├── config.py              Settings from environment variables (S10)
│   ├── qa_utils/              text parsers, validators (S1), collection checks (S2), data loaders (S3),
│   │                          pricing (S5), auth service and environment config (S6)
│   ├── pages_model/           the pure-Python Page Object model + FakeDriver (S4)
│   ├── pages_selenium/        plain-Selenium Page Objects with explicit waits (S8–S9)
│   ├── pages/                 the Selene Page Objects: Login, Dashboard, PIM, components (S10)
│   └── api/                   SimpleBooksClient, models, retry, in-memory fake API (S7)
├── config/                    dev / staging / prod settings (S6–S7)
├── schemas/                   JSON schemas for the API responses (S7)
├── data/                      test data in JSON and CSV
├── tests/
│   ├── conftest.py            shared fixtures from S6–S7: config, users, auth service
│   ├── unit/                  S1–S6 and S10 unit tests
│   ├── api/                   Simple Books API tests + their fixtures (S7)
│   └── ui/                    OrangeHRM and the-internet: plain Selenium (S8–S9), Selene + POM (S10)
├── conftest.py                settings, app (Selene), driver (Selenium), Allure hooks, --env / --api-mode
├── pytest.ini                 pythonpath, testpaths, markers, strict mode
├── requirements.txt
├── allurerc.yml
├── .github/workflows/tests.yml
└── course/session_01 … session_10/
                               each session's original code (examples, challenges, solutions),
                               runnable on its own:  cd course/session_04 && pytest -q
```

## 6. Versions checked (December 2026)

Selene 2.0.0rc10 · Selenium ≥ 4.43, < 5 · pytest 9 · allure-pytest 2.16.2 · Allure Report 3 (npm) ·
actions/checkout@v7 · actions/setup-python@v7 · actions/upload-artifact@v7 · actions/download-artifact@v8 · actions/setup-node@v7.

In the final framework the Session 5 exercise test `test_total_with_standard_vat` is already fixed (it follows `VAT_RATE`);
the original failing version stays in `course/session_05` for practice.

Selectors were checked on OrangeHRM OS 5.9.1 (public demo). The demo is shared by thousands of learners,
so its data changes all the time: the tests check rules (for example *"the record count matches the table"*),
not fixed numbers.

---

## Pe scurt, în română

Acesta este proiectul de portofoliu al cursului **Python for Test Automation** (QualiAdept).

* **Instalare:** `python -m venv .venv`, activezi mediul, apoi `pip install -r requirements.txt`.
* **Rulare:** `pytest -m unit` (fără browser), `pytest -m api` (Simple Books simulat; `--api-mode live` pentru API-ul real), `pytest -m ui` (OrangeHRM, Chrome fără fereastră). Ca să vezi browserul: `set HEADLESS=false`.
* **Raport Allure:** `pytest --alluredir=allure-results`, apoi `npx --yes allure generate ./allure-results` și `npx --yes allure open`.
* **CI:** la fiecare `push`, GitHub Actions rulează testele unit + API, apoi UI, și publică raportul Allure ca artefact.
* **Codul fiecărei sesiuni** (exemple, provocări, soluții) este în `course/session_NN/` și se rulează din folderul respectiv.

© QualiAdept – Python for Test Automation
