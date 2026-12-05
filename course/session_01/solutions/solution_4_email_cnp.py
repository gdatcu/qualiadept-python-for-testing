import re
from datetime import date

CONTROL_KEY = "279146358279"
CENTURY = {"1": 1900, "2": 1900, "3": 1800, "4": 1800, "5": 2000, "6": 2000}
VALID_COUNTIES = {f"{i:02d}" for i in range(1, 47)} | {"51", "52"}
EMAIL_PATTERN = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")

def cnp_control_digit(first12: str) -> int:
    total = sum(int(digit) * int(key) for digit, key in zip(first12, CONTROL_KEY))
    rest = total % 11
    return 1 if rest == 10 else rest

def make_test_cnp(s, yy, mm, dd, county, serial):
    first12 = f"{s}{yy:02d}{mm:02d}{dd:02d}{county}{serial:03d}"
    return first12 + str(cnp_control_digit(first12))

def is_valid_email(email: str) -> bool:
    return EMAIL_PATTERN.fullmatch(email) is not None

def is_valid_cnp(cnp: str) -> bool:
    if not re.fullmatch(r"[1-9]\d{12}", cnp):
        return False
    s, yy, mm, dd, county = cnp[0], cnp[1:3], cnp[3:5], cnp[5:7], cnp[7:9]
    if s in CENTURY:
        try:
            date(CENTURY[s] + int(yy), int(mm), int(dd))
        except ValueError:
            return False
    if county not in VALID_COUNTIES:
        return False
    return int(cnp[12]) == cnp_control_digit(cnp[:12])

print(make_test_cnp(2, 1, 2, 28, "12", 7), is_valid_cnp("2010228120079"))   # → 2010228120079 True
