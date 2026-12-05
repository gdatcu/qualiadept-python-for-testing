# QualiAdept – Python for Test Automation · Session 10: source code

The complete Session 10 framework (Selene + Page Object Model + Allure + GitHub Actions),
the examples from every chapter, the 4 challenges, their solutions and tests.

## Structure

```
QA_Python_Session_10_Source_Code/
├── src/            config.py, pages/ (LoginPage, DashboardPage, PimPage, components/)
├── tests/          unit/ (no browser) and ui/ (OrangeHRM, Selene)
├── data/           invalid_logins.json
├── conftest.py     the app fixture, screenshot on failure, environment.properties
├── .github/workflows/tests.yml
├── examples/       the chapter examples (the Selene ones need Chrome and internet)
├── challenges/     the challenge starter code
└── solutions/      the reference solutions
```

## Quick start

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
pytest -m unit -q                # unit tests + challenges, no browser
pytest -m ui -q                  # UI tests on the OrangeHRM demo (headless Chrome)
pytest --alluredir=allure-results && npx --yes allure generate ./allure-results
```

Versions checked in December 2026: Selene 2.0.0rc10, Selenium 4.43+ (<5), allure-pytest 2.16.2,
Allure Report 3 (npm), GitHub Actions: checkout@v7, setup-python@v7, upload-artifact@v7, download-artifact@v8, setup-node@v7.
To watch the tests locally: set the environment variable HEADLESS=false.
