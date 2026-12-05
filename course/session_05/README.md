# QualiAdept – Python for Test Automation · Session 5: source code

All the code from the Session 5 course material (Pytest Fundamentals & Native Assertions), in the portfolio project layout.
The examples were run and verified; the expected results are in the `# →` comments.

## Structure

```
QA_Python_Session_5_Source_Code/
├── src/qa_utils/pricing.py    the component under test: discounts, total with coupon and VAT (21%), price formatting
├── tests/unit/
│   ├── test_pricing.py        native asserts, pytest.raises, pytest.approx
│   ├── test_checkout.py       markers: smoke, regression, slow, skipif, xfail(strict)
│   └── test_challenges_s5.py  runs the challenge solutions, with their verification tests
├── examples/                   the chapter examples (run with: python -m examples.ch03_assertions_and_reports)
├── challenges/                 the starter code of the 4 challenges
├── solutions/                  the reference solutions (each one also runs its verification tests)
├── pytest.ini                 configuration: pythonpath, testpaths, addopts = -ra, strict_markers, markers
└── requirements.txt           pytest>=9.1
```

## Quick start

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # macOS / Linux
pip install -r requirements.txt
pytest -q                       # the whole suite
pytest -v -m smoke              # smoke tests only
pytest -v -k "discount and not full"
```

**Note:** `tests/unit/test_pricing.py::test_total_with_standard_vat` fails **on purpose** (it was written with 19% VAT),
so you can practise reading the failure report. Fixing it is part of the Practical mission (Chapter 8).
One test is skipped (the payment sandbox is not configured) and one is `xfail` (the known bug BUG-217).
