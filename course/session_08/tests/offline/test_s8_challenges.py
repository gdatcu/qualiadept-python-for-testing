"""Offline tests for Session 8: they check the reference solutions, without a browser. Run with: pytest tests/offline -q"""
from solutions.solution_1_css_attr import *  # noqa: F401,F403
from solutions.solution_2_xpath_literal import *  # noqa: F401,F403
from solutions.solution_3_table_rows import *  # noqa: F401,F403
from solutions.solution_4_pim_search import *  # noqa: F401,F403


def test_challenge_1():
    assert css_attr("input", name="username") == "input[name='username']"
    assert css_attr("button", type="submit") == "button[type='submit']"
    assert css_attr("button", data_testid="login-submit") == "button[data-testid='login-submit']"
    assert css_attr("input", placeholder="Type for hints...") == "input[placeholder='Type for hints...']"
    assert css_attr("input", type="password", name="password") == "input[type='password'][name='password']"
    assert css_attr("a", title="O'Brien") == "a[title='O\\'Brien']"
    assert css_attr("div") == "div"

def test_challenge_2():
    assert xpath_literal("Admin") == "'Admin'"
    assert xpath_literal("O'Brien") == '"O\'Brien"'
    assert xpath_literal('He said "it\'s ok"') == 'concat(\'He said "it\', "\'", \'s ok"\')'
    assert button_by_text("Search") == "//button[normalize-space()='Search']"
    assert button_by_text("Don't save") == '//button[normalize-space()="Don\'t save"]'

def test_challenge_3():
    headers = ["Id", "First (& Middle) Name", "Last Name"]
    rows = [["0420", "Lucas", "Andrade"], ["0421", " John ", "Tester2806"], ["0422", "John", ""]]
    records = rows_to_dicts(headers, rows)
    assert records[0] == {"Id": "0420", "First (& Middle) Name": "Lucas", "Last Name": "Andrade"}
    assert records[1]["First (& Middle) Name"] == "John"
    assert records[2]["Last Name"] is None
    assert find_row(records, {"Id": "0421"})["Last Name"] == "Tester2806"
    assert find_row(records, {"First (& Middle) Name": "John", "Last Name": None})["Id"] == "0422"
    assert find_row(records, {"Id": "9999"}) is None
    try:
        rows_to_dicts(headers, [["0423", "Ana"]])
        raise AssertionError("ValueError was expected")
    except ValueError:
        pass

def test_challenge_4():
    panel = EmployeeSearchPanel(FakePimDriver())
    assert panel.result_ids() == ["0420", "0421", "0422"]
    panel.search_by_id("0421")
    assert panel.result_ids() == ["0421"]
    panel.search_by_id("0420")
    assert panel.result_ids() == ["0420"]
    panel.search_by_id("9999")
    assert panel.result_ids() == []
    panel.search_by_id("")
    assert len(panel.result_ids()) == 3
