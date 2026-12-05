"""Session 3 – the examples from Chapter 3 (run and verified)."""

# -------------------- Example 1 --------------------
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:          # a temporary folder, deleted automatically at the end
    log_file = Path(tmp) / "run.log"

    with open(log_file, mode="w", encoding="utf-8") as f:     # "w" = write (overwrites)
        for line in ["PASS test_login", "FAIL test_checkout"]:
            f.write(f"{line}\n")

    with open(log_file, mode="a", encoding="utf-8") as f:     # "a" = append at the end
        f.write("[AUDIT] run finished\n")

    with open(log_file, encoding="utf-8") as f:               # default "r" = read
        for number, line in enumerate(f, start=1):
            print(number, line.rstrip("\n"))
    print("The file is closed:", f.closed)
# → 1 PASS test_login
# → 2 FAIL test_checkout
# → 3 [AUDIT] run finished
# → The file is closed: True

# -------------------- Example 2 --------------------
name = "Ștefan from Timișoara"

# 1. cp1252 (the old Western Windows encoding) has no letter Ș
try:
    name.encode("cp1252")
except UnicodeEncodeError as e:
    print("UnicodeEncodeError:", e.reason)     # → UnicodeEncodeError: character maps to <undefined>

# 2. UTF-8 bytes read wrongly as cp1252: "mojibake"
raw_bytes = name.encode("utf-8")
print(raw_bytes.decode("cp1252", errors="replace"))   # → È˜tefan from TimiÈ™oara

# 3. The correct version: the same encoding for writing and reading
print(raw_bytes.decode("utf-8"))                      # → Ștefan from Timișoara

# -------------------- Example 3 --------------------
import json, tempfile
from pathlib import Path

# 1. json.loads(): parsing a response received from the server
raw = '{"status": 200, "user": {"id": 101, "email": "alex@qa.ro", "active": true, "phone": null}}'
data = json.loads(raw)
print(data["user"]["email"], data["user"]["active"], data["user"]["phone"])   # → alex@qa.ro True None

# 2. json.dumps(): serialising a payload, with or without escaping diacritics
payload = {"name": "Maria Pop", "city": "Brașov", "roles": ["tester"]}
print(json.dumps(payload))
# → {"name": "Maria Pop", "city": "Bra\u0219ov", "roles": ["tester"]}
print(json.dumps(payload, ensure_ascii=False))
# → {"name": "Maria Pop", "city": "Brașov", "roles": ["tester"]}

# 3. json.dump() and json.load(): saving and loading test data
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "test_credentials.json"
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
    with open(path, encoding="utf-8") as f:
        loaded = json.load(f)
assert loaded == payload
print("The data was saved and reloaded identically")   # → The data was saved and reloaded identically

# -------------------- Example 4 --------------------
import json

broken_response = '{\n  "id": 7,\n  "email": "ana@qa.ro",\n}'      # an extra comma before }
try:
    json.loads(broken_response)
except json.JSONDecodeError as e:
    print(f"Invalid JSON at line {e.lineno}, column {e.colno}: {e.msg}")
# → Invalid JSON at line 4, column 1: Expecting property name enclosed in double quotes
print(issubclass(json.JSONDecodeError, ValueError))      # → True

# -------------------- Example 5 --------------------
import csv, tempfile
from pathlib import Path

content = """username,password,expected_status
admin_qa,Pass123!,200
standard_user,User987!,200
blocked_user,WrongPass,401
"""

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "users_test_data.csv"
    path.write_text(content, encoding="utf-8")

    with open(path, newline="", encoding="utf-8") as f:
        cases = list(csv.DictReader(f))

print(cases[0])
# → {'username': 'admin_qa', 'password': 'Pass123!', 'expected_status': '200'}
print(type(cases[0]["expected_status"]).__name__)    # → str
print(cases[0]["expected_status"] == 200)            # → False
print(int(cases[0]["expected_status"]) == 200)       # → True

# -------------------- Example 6 --------------------
import csv, io

results = [
    {"test": "test_login", "status": "PASS", "duration_ms": 412},
    {"test": "test_checkout", "status": "FAIL", "duration_ms": 1830},
]
buffer = io.StringIO()                     # an in-memory "file", so we can see the result
writer = csv.DictWriter(buffer, fieldnames=["test", "status", "duration_ms"], lineterminator="\n")
writer.writeheader()
writer.writerows(results)
print(buffer.getvalue(), end="")
# → test,status,duration_ms
# → test_login,PASS,412
# → test_checkout,FAIL,1830

# -------------------- Example 7 --------------------
from pathlib import Path

DATA_DIR = Path("tests") / "data"
DATA_FILE = DATA_DIR / "users.json"

print(DATA_FILE.as_posix())          # → tests/data/users.json
print(DATA_FILE.name)                # → users.json
print(DATA_FILE.stem, DATA_FILE.suffix)   # → users .json
print(DATA_FILE.parent.as_posix())   # → tests/data
print(DATA_FILE.with_suffix(".csv").name)   # → users.csv

# -------------------- Example 8 --------------------
from pathlib import Path

# In a .py file, __file__ is the path of the current file.
# In the in-browser compiler or the console it does not exist, so we have a fallback.
BASE_DIR = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
DATA_FILE = BASE_DIR / "data" / "user_data.json"

print(BASE_DIR.is_dir())             # → True
print(DATA_FILE.name)                # → user_data.json

# -------------------- Example 9 --------------------
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    report = Path(tmp) / "report.txt"
    report.write_text("3 PASS, 1 FAIL\n", encoding="utf-8")
    print(report.exists(), report.read_text(encoding="utf-8").strip())   # → True 3 PASS, 1 FAIL
print(report.exists())                                                   # → False
