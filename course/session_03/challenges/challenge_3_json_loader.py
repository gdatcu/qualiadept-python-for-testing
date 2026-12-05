# Starter code – Challenge 3
import json
from pathlib import Path

class InvalidTestDataError(Exception):
    """The test data file is missing or does not respect the expected format."""

def load_test_data(path, required_fields: tuple) -> list:
    # 1. Turn path into a Path and check .exists()
    # 2. Read with encoding="utf-8" and json.loads, catch json.JSONDecodeError (e.lineno)
    # 3. Check the type (list) and the mandatory fields of every record
    pass

# Verification tests (uncomment them after you write your solution):
# # Verification tests – Challenge 3
# import tempfile
# from pathlib import Path
#
# with tempfile.TemporaryDirectory() as tmp:
#     folder = Path(tmp)
#     good = folder / "users.json"
#     good.write_text('[{"email": "ana@qa.ro", "role": "admin"}, {"email": "Ștefan@qa.ro", "role": "viewer"}]', encoding="utf-8")
#     assert load_test_data(good, ("email", "role"))[1]["email"] == "Ștefan@qa.ro"
#     assert load_test_data(str(good), ()) == load_test_data(good, ())
#
#     def message(file_name, content=None, fields=("email", "role")):
#         p = folder / file_name
#         if content is not None:
#             p.write_text(content, encoding="utf-8")
#         try:
#             load_test_data(p, fields)
#         except InvalidTestDataError as e:
#             return str(e)
#         return "no error"
#
#     assert message("missing.json") == "missing.json: the file does not exist"
#     assert message("broken.json", '[\n  {"email": "a@b.ro",}\n]') == "broken.json: invalid JSON at line 2"
#     assert message("object.json", '{"email": "a@b.ro"}') == "object.json: a list of records was expected"
#     assert message("incomplete.json", '[{"email": "a", "role": "x"}, {"role": "y"}, {}]') == \
#         "incomplete.json: missing fields -> #2: email; #3: email, role"
# print("Challenge 3: all tests passed")   # → Challenge 3: all tests passed
