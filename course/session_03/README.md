# QualiAdept – Python for Test Automation · Session 3: source code

All the code from the Session 3 course material, organised following the structure of the framework we build throughout the course (`src/qa_utils/`, `data/`, `tests/`).
Every example was run and verified; the expected results are in the `# →` comments.

## Structure

```
QA_Python_Session_3_Source_Code/
├── src/qa_utils/data_loaders.py   the challenge solutions, as a reusable module
├── examples/                  the examples from each chapter (run them with: python examples/<file>.py)
├── challenges/                the starter code of the challenges (for you to complete)
├── data/                      test data used in the challenges
├── tests/unit/                the automated tests: pytest -q
├── pytest.ini
└── requirements.txt
```

## Quick start

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
pytest -q                     # runs the tests against the reference solutions
```

To check your own solutions: complete the files in `challenges/`, uncomment the tests at the end of each file and run it with `python`.

In `data/` you will find the test data files used by `load_test_data` and `load_csv_cases`. The project also includes the Session 2 module (`src/qa_utils/collections_checks.py`, with its tests), because the framework grows from one session to the next.
