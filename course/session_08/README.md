# QualiAdept – Python for Test Automation · Session 8: source code

Introduction to Selenium WebDriver & Locator Strategies. All the code from the Session 8 course material, organised as a ready-to-run Python project.

- The **offline** examples (the DOM lab with `lxml`, the fragility detector, the Page Object with a simulated driver, the challenges) were **run and verified**. The expected results are in the `# →` comments.
- The **Selenium** code (fixture, Page Objects, UI tests, the examples in `examples/selenium/`) was compiled and checked against the official Selenium 4 documentation. The locators were checked live on the OrangeHRM demo in December 2026. You run it on your own computer, with Google Chrome installed.

## Structure

```
QA_Python_Session_8_Source_Code/
  challenges/challenge_1_css_attr.py
  challenges/challenge_2_xpath_literal.py
  challenges/challenge_3_table_rows.py
  challenges/challenge_4_pim_search.py
  conftest.py
  examples/ch02_w3c_protocol.py
  examples/ch04_dom_lab.py
  examples/ch06_relative_xpath.py
  examples/ch07_robust_locators.py
  examples/ch08_interactions.py
  examples/ch09_page_object_fake.py
  examples/selenium/ch03_first_script_1.py
  examples/selenium/ch03_first_script_2.py
  examples/selenium/ch04_locator_strategies_1.py
  examples/selenium/ch05_css_on_pim_1.py
  examples/selenium/ch06_relative_locators_1.py
  examples/selenium/ch08_interactions_1.py
  examples/selenium/ch08_interactions_2.py
  examples/selenium/ch08_interactions_3.py
  pytest.ini
  requirements.txt
  solutions/__init__.py
  solutions/solution_1_css_attr.py
  solutions/solution_2_xpath_literal.py
  solutions/solution_3_table_rows.py
  solutions/solution_4_pim_search.py
  src/pages/__init__.py
  src/pages/dashboard_page.py
  src/pages/login_page.py
  src/pages/web_base_page.py
  tests/offline/test_s8_challenges.py
  tests/ui/test_login.py
  tests/ui/test_smoke.py
```

The `conftest.py` + `src/pages/` + `tests/ui/` layout is the one used by the course repository, `qualiadept-python-for-testing/`. You can copy these three items straight into your project.

## Quick start (Windows PowerShell)

```bash
python -m venv .venv
.venv\Scripts\activate            # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt

pytest tests/offline -q            # the challenges (reference solutions), no browser
python examples/ch04_dom_lab.py        # the offline DOM lab

pytest -m ui -v                    # the UI tests on OrangeHRM (Chrome, headless by default)
$env:HEADLESS="0"; pytest -m ui -v # with the browser visible
```

You don't need to download any driver: **Selenium Manager** (included in Selenium since 4.6) finds and downloads the `chromedriver` that matches your Chrome version automatically.

## Notes

- The OrangeHRM demo (`https://opensource-demo.orangehrmlive.com`) is public and shared: its data (employees, the displayed user name) changes from hour to hour, and the server can be slow. The tests only check stable elements of the application.
- The `Admin` / `admin123` credentials are the demo's public ones. In a real project you read them from environment variables (Session 10).
- The files in `challenges/` contain the starter code and, commented out at the end, the verification tests. The reference solutions are in `solutions/`.
