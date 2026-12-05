"""Automated tests for Session 3. Run with: pytest -q"""
from qa_utils.data_loaders import *  # noqa: F401,F403

def test_challenge_1_json_payload():
    user = parse_and_validate_user('{"user_id": 7, "email": "  Ana.Pop@QA.ro ", "role": "admin", "extra": 1}')
    assert user == {"user_id": 7, "email": "ana.pop@qa.ro", "role": "admin"}

    def error_message(raw):
        try:
            parse_and_validate_user(raw)
        except InvalidPayloadError as e:
            return str(e)
        return "no error"

    assert error_message('{"user_id": 7,}').startswith("Invalid JSON")
    assert error_message('[1, 2, 3]') == "The payload must be a JSON object"
    assert error_message('{"user_id": 7}') == "Missing fields: email, role"
    assert error_message('{"user_id": "7", "email": "a@b.ro", "role": "x"}') == "user_id must be an integer"
    assert error_message('{"user_id": true, "email": "a@b.ro", "role": "x"}') == "user_id must be an integer"
    assert issubclass(InvalidPayloadError, ValueError)

def test_challenge_2_run_metrics():
    r1 = {"name": "test_login", "status": "passed", "duration_ms": 420}
    r2 = {"name": "test_checkout", "status": "failed", "duration_ms": 1830}
    r3 = {"name": "test_logout", "status": "passed", "duration_ms": 95}
    assert build_execution_metrics(r1, r2, r3) == {
        "total_tests": 3, "passed_tests": 2, "failed_tests": 1, "average_duration_ms": 781.7}
    assert build_execution_metrics() == {
        "total_tests": 0, "passed_tests": 0, "failed_tests": 0, "average_duration_ms": 0.0}
    results = [r1, r3]
    assert build_execution_metrics(*results)["passed_tests"] == 2
    try:
        build_execution_metrics({"name": "test_x", "status": "PASS", "duration_ms": 1})
        raise AssertionError("a ValueError was expected")
    except ValueError as e:
        assert "test_x" in str(e)

def test_challenge_3_json_loader():
    import tempfile
    from pathlib import Path

    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        good = folder / "users.json"
        good.write_text('[{"email": "ana@qa.ro", "role": "admin"}, {"email": "Ștefan@qa.ro", "role": "viewer"}]', encoding="utf-8")
        assert load_test_data(good, ("email", "role"))[1]["email"] == "Ștefan@qa.ro"
        assert load_test_data(str(good), ()) == load_test_data(good, ())

        def message(file_name, content=None, fields=("email", "role")):
            p = folder / file_name
            if content is not None:
                p.write_text(content, encoding="utf-8")
            try:
                load_test_data(p, fields)
            except InvalidTestDataError as e:
                return str(e)
            return "no error"

        assert message("missing.json") == "missing.json: the file does not exist"
        assert message("broken.json", '[\n  {"email": "a@b.ro",}\n]') == "broken.json: invalid JSON at line 2"
        assert message("object.json", '{"email": "a@b.ro"}') == "object.json: a list of records was expected"
        assert message("incomplete.json", '[{"email": "a", "role": "x"}, {"role": "y"}, {}]') == \
            "incomplete.json: missing fields -> #2: email; #3: email, role"

def test_challenge_4_csv_cases():
    import tempfile
    from pathlib import Path

    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp) / "login_cases.csv"
        f.write_text("username,password,expected_status\n"
                     "admin_qa,Pass123!,200\n"
                     "blocked_user,Pass123!,403\n"
                     "typo_user,x,OK\n"
                     "ion.ștefan,Parolă1!, 401 \n", encoding="utf-8")
        cases, errors = load_csv_cases(f)
        assert [c["username"] for c in cases] == ["admin_qa", "blocked_user", "ion.ștefan"]
        assert cases[2]["expected_status"] == 401
        assert errors == ["line 4: expected_status 'OK' is not a number"]

        g = Path(tmp) / "no_status.csv"
        g.write_text("username,parola\nana,x\n", encoding="utf-8")
        try:
            load_csv_cases(g)
            raise AssertionError("a ValueError was expected")
        except ValueError as e:
            assert str(e) == "Incomplete header, missing: expected_status, password"
