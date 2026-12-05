"""Session 1 – the examples from Chapter 4 (run and verified)."""

# -------------------- Example 1 --------------------
import re

log_message = "2026-10-11 [INFO] Utilizatorul 741 a generat tranzacția TXN-984211 cu succes."

match = re.search(r"TXN-\d+", log_message)
if match:
    print(match.group(0))   # → TXN-984211
    print(match.span())     # → (56, 66)

# -------------------- Example 2 --------------------
import re

print(re.match(r"\d{4}", "2026-10-11 [INFO]").group())   # → 2026   (only at the START)
print(re.match(r"INFO", "2026-10-11 [INFO]"))             # → None
print(re.search(r"INFO", "2026-10-11 [INFO]").group())    # → INFO   (anywhere in the text)
print(bool(re.fullmatch(r"\d{3}", "503")))                # → True   (the WHOLE text)
print(bool(re.fullmatch(r"\d{3}", "5034")))               # → False

print(re.findall(r"\b[45]\d{2}\b", "codes: 200 404 503 201 418 5000"))    # → ['404', '503', '418']
print(re.split(r"\s*[,;]\s*", "smoke , regression;api ,ui"))              # → ['smoke', 'regression', 'api', 'ui']
print(re.sub(r"\d{4}-\d{4}-\d{4}-(\d{4})", r"****-****-****-\1", "card 4111-1111-1111-1234 ok"))
# → card ****-****-****-1234 ok
print(re.search(r"error", "Fatal ERROR here", re.IGNORECASE).group())     # → ERROR

# -------------------- Example 3 --------------------
import re

LOG_PATTERN = re.compile(
    r"^(?P<date>\d{4}-\d{2}-\d{2}) (?P<time>\d{2}:\d{2}:\d{2}),\d{3} "
    r"(?P<level>[A-Z]+) \[(?P<service>[\w-]+)\] "
    r"HTTP (?P<status>\d{3}) (?P<method>GET|POST|PUT|PATCH|DELETE) (?P<path>\S+) "
    r"took (?P<ms>\d+)ms"
)

line = "2026-10-11 14:03:27,512 ERROR [order-service] HTTP 503 POST /api/v1/orders took 2350ms req_id=7f3a9c"
m = LOG_PATTERN.match(line)
print(m["level"], m["status"], m["path"], int(m["ms"]))   # → ERROR 503 /api/v1/orders 2350
print(m.groupdict()["service"])                            # → order-service

# -------------------- Example 4 --------------------
import re

text = "[TAG: A] alt text [TAG: B]"
print(re.search(r"\[TAG: (.*)\]", text).group(1))    # → A] alt text [TAG: B
print(re.search(r"\[TAG: (.*?)\]", text).group(1))   # → A
print(re.findall(r"\[TAG: ([^\]]+)\]", text))        # → ['A', 'B']

# -------------------- Example 5 --------------------
import re

EMAIL_PATTERN = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")

def is_valid_email(email: str) -> bool:
    return EMAIL_PATTERN.fullmatch(email) is not None

for email in ["ana.pop@qualiadept.eu", "qa+test@mail.co.uk", "ana@@x.ro",
              "fara-arond.ro", "a@b.c", "x@domeniu", ".x@y.ro"]:
    print(f"{email:<22} {is_valid_email(email)}")
# → ana.pop@qualiadept.eu  True
# → qa+test@mail.co.uk     True
# → ana@@x.ro              False
# → fara-arond.ro          False
# → a@b.c                  False
# → x@domeniu              False
# → .x@y.ro                True

# -------------------- Example 6 --------------------
import re
from datetime import date

CONTROL_KEY = "279146358279"
CENTURY = {"1": 1900, "2": 1900, "3": 1800, "4": 1800, "5": 2000, "6": 2000}
VALID_COUNTIES = {f"{i:02d}" for i in range(1, 47)} | {"51", "52"}

def cnp_control_digit(first12: str) -> int:
    total = sum(int(digit) * int(key) for digit, key in zip(first12, CONTROL_KEY))
    rest = total % 11
    return 1 if rest == 10 else rest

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

def make_test_cnp(s, yy, mm, dd, county, serial):
    """Generates a FICTITIOUS, structurally valid CNP for test data."""
    first12 = f"{s}{yy:02d}{mm:02d}{dd:02d}{county}{serial:03d}"
    return first12 + str(cnp_control_digit(first12))

cnp = make_test_cnp(1, 90, 5, 15, "40", 123)
print(cnp, is_valid_cnp(cnp))                     # → 1900515401234 True
print(is_valid_cnp(cnp[:12] + "5"))               # → False   (wrong check digit)
print(is_valid_cnp(make_test_cnp(6, 5, 2, 29, "12", 11)))   # → False   (29.02.2005 does not exist)
print(is_valid_cnp(make_test_cnp(5, 4, 2, 29, "52", 501)))  # → True    (2004 is a leap year)
print(is_valid_cnp("123"))                        # → False
