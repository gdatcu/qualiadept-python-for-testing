# Starter code – Challenge 1
import json

class InvalidPayloadError(ValueError):
    """The received payload does not respect the expected contract."""

def parse_and_validate_user(raw_payload: str) -> dict:
    # 1. json.loads inside a try/except json.JSONDecodeError
    # 2. Check the type (dict) and the mandatory fields
    # 3. Check the type of user_id (int, but not bool)
    # 4. Return the normalised data
    pass

# Verification tests (uncomment them after you write your solution):
# # Verification tests – Challenge 1
# user = parse_and_validate_user('{"user_id": 7, "email": "  Ana.Pop@QA.ro ", "role": "admin", "extra": 1}')
# assert user == {"user_id": 7, "email": "ana.pop@qa.ro", "role": "admin"}
#
# def error_message(raw):
#     try:
#         parse_and_validate_user(raw)
#     except InvalidPayloadError as e:
#         return str(e)
#     return "no error"
#
# assert error_message('{"user_id": 7,}').startswith("Invalid JSON")
# assert error_message('[1, 2, 3]') == "The payload must be a JSON object"
# assert error_message('{"user_id": 7}') == "Missing fields: email, role"
# assert error_message('{"user_id": "7", "email": "a@b.ro", "role": "x"}') == "user_id must be an integer"
# assert error_message('{"user_id": true, "email": "a@b.ro", "role": "x"}') == "user_id must be an integer"
# assert issubclass(InvalidPayloadError, ValueError)
# print("Challenge 1: all tests passed")   # → Challenge 1: all tests passed
