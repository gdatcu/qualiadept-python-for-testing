# QualiAdept – Python for Test Automation · Session 7: source code

The course project `qualiadept-python-for-testing`, as it stands at the end of Session 7:
automated REST API testing with `requests`, `jsonschema`, `unittest.mock` and pytest.
The API used: the Simple Books API (https://simple-books-api.click), verified in December 2026.

## Structure (the new files in Session 7)

```
qualiadept-python-for-testing/
├── conftest.py              + the --api-mode option (fake | live)
├── pytest.ini               + the api marker
├── schemas/                 the JSON schemas: book_summary, book_detail, order, error
├── src/api/
│   ├── client.py            SimpleBooksClient (base URL, timeout, Bearer token)
│   ├── models.py            OrderRequest, Order (serialisation / deserialisation)
│   ├── retry.py             call_with_retry (controlled retry)
│   └── fake_simple_books.py the local training server (real responses, no network)
├── tests/api/               conftest.py (api, api_token, auth_api, order_factory, schema) + 6 test files
├── examples/s7/             the course demos + the pytest versions of the challenges
├── challenges/              the starter code of the 4 challenges + the verification tests
└── solutions/               the reference solutions (run directly with python)
```

## Quick start

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
pytest -q                       # local server by default: all pass + 6 xfailed (BUG-142, BUG-API-7)
pytest -v tests/api             # only the API tests
pytest tests/api --api-mode live -v      # against the real Simple Books API (needs internet)
pytest -q examples/s7/test_challenge_1_order_request.py examples/s7/test_challenge_2_book_validation.py examples/s7/test_challenge_3_order_lifecycle.py examples/s7/test_challenge_4_retry.py
```

Optional: `set QA_API_TOKEN=...` (macOS/Linux: `export QA_API_TOKEN=...`) to use an existing token.
Without the variable, the tests automatically register a new client, once per run.

Note: two demos in `examples/s7/` fail ON PURPOSE (`test_weak_assertions.py::test_strong`,
`test_header_leak.py::test_naive_shared_session_leaks_the_token`). Run them separately, as the course shows.
