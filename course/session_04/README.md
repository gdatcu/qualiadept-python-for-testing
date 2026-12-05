# QualiAdept – Python for Test Automation · Session 4: source code

All the code from the Session 4 course material, organised in the layout of the course portfolio project.
Every example was run and verified; the expected results are in the `# →` comments.

## Structure

```
QA_Python_Session_4_Source_Code/
├── src/
│   └── pages/                 Page Objects: FakeDriver, BasePage, LoginPage, DashboardPage, PimPage
│       └── components/        components composed into pages (MainMenu)
├── tests/
│   └── unit/                  the automated tests: pytest -q
├── examples/                   the examples from each chapter (e.g. python examples/ch04_composition_and_pom.py)
├── challenges/                 the starter code of the 4 challenges (for you to complete)
├── solutions/                  the reference solutions
├── pytest.ini
└── requirements.txt
```

## Quick start

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
pytest -q                     # runs the page tests and the challenge tests
```

`FakeDriver` simulates the OrangeHRM demo application, so the tests run without a browser and without internet access.
In Session 8 we keep the pages in `src/pages/` and only replace the driver with Selenium WebDriver.
