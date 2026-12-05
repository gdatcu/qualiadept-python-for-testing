# Starter code
import re
from datetime import date

CONTROL_KEY = "279146358279"

def cnp_control_digit(first12: str) -> int:
    pass

def make_test_cnp(s, yy, mm, dd, county, serial):
    first12 = f"{s}{yy:02d}{mm:02d}{dd:02d}{county}{serial:03d}"
    return first12 + str(cnp_control_digit(first12))

def is_valid_email(email: str) -> bool:
    pass

def is_valid_cnp(cnp: str) -> bool:
    pass

# Verification tests:
# # Verification tests – Challenge 4
# assert is_valid_email("ana.pop@qualiadept.eu")
# assert not is_valid_email("ana@@qualiadept.eu")
# assert not is_valid_email("ana.pop@qualiadept")
# valid = make_test_cnp(2, 1, 2, 28, "12", 7)
# assert valid == "2010228120079" and is_valid_cnp(valid)
# assert not is_valid_cnp(valid[:12] + "0")                    # wrong check digit
# assert not is_valid_cnp(make_test_cnp(1, 85, 4, 31, "40", 1))  # 31 April does not exist
# assert not is_valid_cnp(make_test_cnp(1, 85, 4, 30, "49", 1))  # non-existent county
# assert not is_valid_cnp("19005154012")                       # too short
# assert cnp_control_digit("190051540003") == 1                # remainder 10 becomes 1
# print("Challenge 4: all tests passed")   # → Challenge 4: all tests passed
