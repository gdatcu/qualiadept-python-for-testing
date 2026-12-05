"""Automated tests for the Session 5 challenges: run each reference solution together with its verification tests."""
import contextlib
import io


def _run_solution(pytestconfig, filename):
    """Runs the solution file and returns what it printed."""
    code = (pytestconfig.rootpath / "solutions" / filename).read_text(encoding="utf-8")
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        exec(compile(code, filename, "exec"), {"__name__": "challenge"})
    return output.getvalue()


def test_challenge_1(pytestconfig):   # pytestconfig: a built-in fixture (fixtures are covered in Session 6)
    assert "Challenge 1: all tests passed" in _run_solution(pytestconfig, "solution_1_apply_discount_suite.py")

def test_challenge_2(pytestconfig):   # pytestconfig: a built-in fixture (fixtures are covered in Session 6)
    assert "Challenge 2: all tests passed" in _run_solution(pytestconfig, "solution_2_tdd_shipping_cost.py")

def test_challenge_3(pytestconfig):   # pytestconfig: a built-in fixture (fixtures are covered in Session 6)
    assert "Challenge 3: all tests passed" in _run_solution(pytestconfig, "solution_3_fix_ai_tests.py")

def test_challenge_4(pytestconfig):   # pytestconfig: a built-in fixture (fixtures are covered in Session 6)
    assert "Challenge 4: all tests passed" in _run_solution(pytestconfig, "solution_4_mark_the_suite.py")
