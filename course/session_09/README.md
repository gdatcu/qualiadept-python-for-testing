# QualiAdept – Python for Test Automation · Session 9: source code

Explicit waits & advanced web interactions. All the code from the Session 9 course material, organised as a ready-to-run Python project.

- The **offline** examples (the simulated clock, `MiniWait`, custom conditions, window switching, the simulated alerts, iFrames and checkboxes, the capture logic) were **run and verified**. The expected results are in the `# →` comments.
- The **Selenium** code (the fixture with automatic capture on failure, Page Objects, UI tests, the examples in `examples/selenium/`) was compiled and checked against the official Selenium 4 and pytest documentation. The page behaviours were checked live on OrangeHRM and on the-internet.herokuapp.com, in December 2026.
- `LoginPage`, `DashboardPage` and `test_login.py` are the ones from Session 8, included so that the project is complete.

## Structure

```
QA_Python_Session_9_Source_Code/
  challenges/challenge_1_poll_until.py
  challenges/challenge_2_alert_result.py
  challenges/challenge_3_records_found.py
  challenges/challenge_4_orangehrm_dropdown.py
  conftest.py
  examples/ch01_synchronisation.py
  examples/ch02_sleep_trap.py
  examples/ch03_implicit_wait.py
  examples/ch04_webdriverwait.py
  examples/ch05_windows.py
  examples/ch06_alerts.py
  examples/ch07_iframes.py
  examples/ch08_dropdowns_checkboxes.py
  examples/ch10_screenshots.py
  examples/selenium/ch03_implicit_wait_1.py
  examples/selenium/ch04_webdriverwait_1.py
  examples/selenium/ch04_webdriverwait_2.py
  examples/selenium/ch04_webdriverwait_3.py
  examples/selenium/ch05_windows_1.py
  examples/selenium/ch06_alerts_1.py
  examples/selenium/ch07_iframes_1.py
  examples/selenium/ch08_dropdowns_checkboxes_1.py
  examples/selenium/ch08_dropdowns_checkboxes_2.py
  examples/selenium/ch09_javascript_1.py
  examples/selenium/ch09_javascript_2.py
  pytest.ini
  requirements.txt
  solutions/__init__.py
  solutions/solution_1_poll_until.py
  solutions/solution_2_alert_result.py
  solutions/solution_3_records_found.py
  solutions/solution_4_orangehrm_dropdown.py
  src/pages/__init__.py
  src/pages/dashboard_page.py
  src/pages/internet_pages.py
  src/pages/login_page.py
  src/pages/pim_page.py
  src/pages/web_base_page.py
  tests/offline/test_s9_challenges.py
  tests/ui/test_advanced_interactions.py
  tests/ui/test_login.py
  tests/ui/test_pim_filters.py
```

The `conftest.py` + `src/pages/` + `tests/ui/` layout is the one used by the course repository, `qualiadept-python-for-testing/`. The `conftest.py` and `web_base_page.py` in this archive replace the Session 8 versions.

## Quick start (Windows PowerShell)

```bash
python -m venv .venv
.venv\Scripts\activate            # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt

pytest tests/offline -q            # the challenges (reference solutions), no browser
python examples/ch04_webdriverwait.py  # the offline examples, with the simulated clock

pytest -m ui -v                    # the UI tests (Chrome, headless by default)
$env:HEADLESS="0"; pytest -m ui -v # with the browser visible
$env:DEMO_FAIL="1"; pytest -k demo # a deliberately failing test: see the screenshot in artifacts/
```

## Notes

- For every failed UI test, `conftest.py` saves a screenshot (`.png`) and the page HTML (`.html`) into `artifacts/`. Add `artifacts/` to `.gitignore`.
- The OrangeHRM demo (`https://opensource-demo.orangehrmlive.com`) is public and shared: its data changes from hour to hour. The PIM tests check rules (every row has the filtered status), not a fixed number of results.
- The files in `challenges/` contain the starter code and, commented out at the end, the verification tests. The reference solutions are in `solutions/`.
