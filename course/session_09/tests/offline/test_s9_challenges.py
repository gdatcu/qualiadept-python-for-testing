"""Offline tests for Session 9: they check the reference solutions, without a browser. Run with: pytest tests/offline -q"""
from solutions.solution_1_poll_until import *  # noqa: F401,F403
from solutions.solution_2_alert_result import *  # noqa: F401,F403
from solutions.solution_3_records_found import *  # noqa: F401,F403
from solutions.solution_4_orangehrm_dropdown import *  # noqa: F401,F403


def test_challenge_1():
    clock = FakeClock()
    calls = []


    def ready_after_1_2s():
        calls.append(clock.now)
        return "OK" if clock.now >= 1.2 else None


    assert poll_until(ready_after_1_2s, timeout=5, interval=0.5, clock=clock) == "OK"
    assert calls == [0.0, 0.5, 1.0, 1.5]

    clock = FakeClock()
    try:
        poll_until(lambda: False, timeout=2, interval=0.5, clock=clock)
        raise AssertionError("TimeoutError was expected")
    except TimeoutError as e:
        assert "2 s" in str(e)
    assert clock.now == 2.0

    clock = FakeClock()
    attempts = iter([LookupError("not yet"), LookupError("not yet"), "done"])


    def flaky():
        value = next(attempts)
        if isinstance(value, Exception):
            raise value
        return value


    assert poll_until(flaky, timeout=5, clock=clock, ignored=(LookupError,)) == "done"
    try:
        poll_until(lambda: 1 / 0, timeout=5, clock=FakeClock())
        raise AssertionError("ZeroDivisionError should have propagated")
    except ZeroDivisionError:
        pass

def test_challenge_2():
    assert parse_alert_result("You successfully clicked an alert") == {"type": "alert", "value": None}
    assert parse_alert_result("You clicked: Ok") == {"type": "confirm", "value": True}
    assert parse_alert_result(" You clicked: Cancel \n") == {"type": "confirm", "value": False}
    assert parse_alert_result("You entered: QualiAdept") == {"type": "prompt", "value": "QualiAdept"}
    assert parse_alert_result("You entered: Ana Pop") == {"type": "prompt", "value": "Ana Pop"}
    assert parse_alert_result("You entered:") == {"type": "prompt", "value": ""}
    for bad in ["You clicked: Maybe", "", "Hello World!"]:
        try:
            parse_alert_result(bad)
            raise AssertionError(f"ValueError was expected for {bad!r}")
        except ValueError:
            pass

def test_challenge_3():
    assert records_found("(12) Records Found") == 12
    assert records_found("(2) Records Found") == 2
    assert records_found("  (1) Record Found ") == 1
    assert records_found("No Records Found") == 0
    assert records_found("(0) records found") == 0
    for bad in ["12 Records Found", "(abc) Records Found", "Records Found", ""]:
        try:
            records_found(bad)
            raise AssertionError(f"ValueError was expected for {bad!r}")
        except ValueError:
            pass

def test_challenge_4():
    drv = FakeOrangeSelectDriver()
    status = CustomSelect(drv, STATUS_FIELD)
    assert status.selected_text() == "-- Select --"
    assert status.options() == ["Freelance", "Full-Time Contract", "Full-Time Permanent", "Full-Time Probation"]
    assert drv.is_open is False
    assert status.choose("Full-Time Permanent") == "Full-Time Permanent"
    assert drv.is_open is False
    try:
        status.choose("Part-Time")
        raise AssertionError("ValueError was expected")
    except ValueError as e:
        assert "Freelance" in str(e)
    assert drv.is_open is False
    assert status.selected_text() == "Full-Time Permanent"
