# Starter code – Challenge 4
import csv
from pathlib import Path

REQUIRED_COLUMNS = ("username", "password", "expected_status")

def load_csv_cases(path) -> tuple:
    # 1. Open with newline="" and encoding="utf-8", use csv.DictReader
    # 2. Check reader.fieldnames against REQUIRED_COLUMNS
    # 3. For every row: try int(...) on expected_status; on ValueError add a message
    #    (reader.line_num is the current line in the file)
    pass

# Verification tests (uncomment them after you write your solution):
# # Verification tests – Challenge 4
# import tempfile
# from pathlib import Path
#
# with tempfile.TemporaryDirectory() as tmp:
#     f = Path(tmp) / "login_cases.csv"
#     f.write_text("username,password,expected_status\n"
#                  "admin_qa,Pass123!,200\n"
#                  "blocked_user,Pass123!,403\n"
#                  "typo_user,x,OK\n"
#                  "ion.ștefan,Parolă1!, 401 \n", encoding="utf-8")
#     cases, errors = load_csv_cases(f)
#     assert [c["username"] for c in cases] == ["admin_qa", "blocked_user", "ion.ștefan"]
#     assert cases[2]["expected_status"] == 401
#     assert errors == ["line 4: expected_status 'OK' is not a number"]
#
#     g = Path(tmp) / "no_status.csv"
#     g.write_text("username,parola\nana,x\n", encoding="utf-8")
#     try:
#         load_csv_cases(g)
#         raise AssertionError("a ValueError was expected")
#     except ValueError as e:
#         assert str(e) == "Incomplete header, missing: expected_status, password"
# print("Challenge 4: all tests passed")   # → Challenge 4: all tests passed
