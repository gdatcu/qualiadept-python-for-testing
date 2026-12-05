# QualiAdept – Python for Test Automation · Session 6: source code

The course project `qualiadept-python-for-testing`, as it stands at the end of Session 6:
fixtures, parametrization and configuration files. All the code was run before being included in the course.

## Structure

```
qualiadept-python-for-testing/
├── conftest.py              the shared fixtures + the --env option
├── pytest.ini               the pytest configuration (testpaths, markers, xfail_strict)
├── requirements.txt         the dependencies, with pinned versions
├── config/                  dev.json, staging.json, prod.json
├── data/                    users.json, login_cases.json
├── src/qa_utils/            auth.py (the application under test), config.py (loading the environment)
├── tests/unit/              the session's tests
├── examples/s6/             the course demos + the pytest versions of the challenges
├── challenges/              the starter code of the 4 challenges + the verification tests
└── solutions/               the reference solutions (run directly with python)
```

## Quick start

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
pytest -q                       # the tests in tests/: all pass, plus 1 xfailed (BUG-142)
pytest --setup-show tests/unit/test_scopes.py
pytest -v --env prod tests/unit/test_config.py
pytest -q examples/s6/test_challenge_1_login_cases.py
```

Note: some files in `examples/s6/` fail ON PURPOSE, as demos
(`test_teardown_on_failure.py`, `test_marker_typo.py`). Run them separately, as the course shows.

The challenges can also be solved in the in-browser compiler: copy the file from `challenges/`,
complete the functions and run it. If you see the message "all tests passed", you are done.
