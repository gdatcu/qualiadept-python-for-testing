# QualiAdept – Python for Test Automation · Session 1: source code

All the code from the Session 1 course material, organised as a small Python project.
Every example was run and verified; the expected results are in the `# →` comments.

## Structure

```
QA_Python_Session_1_Source_Code/
├── examples/        the examples from each chapter (run with: python examples/ch02_variables_and_types.py)
├── challenges/      the starter code of the 4 challenges (for you to complete)
├── solutions/       the reference solutions
├── tests/          the automated tests: pytest -q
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

To check your own solutions: complete the files in `challenges/`, then copy the verification tests from the end of each file and run them.

Note: `examples/ch01_why_python_api_requests.py` needs internet access and the `requests` library.
All the CNPs in the code are artificially generated for testing.
