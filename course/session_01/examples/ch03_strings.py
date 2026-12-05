"""Session 1 – the examples from Chapter 3 (run and verified)."""

# -------------------- Example 1 --------------------
status_raw = "STATUS:503_SERVICE_UNAVAILABLE"

print(len(status_raw))    # → 30
print(status_raw[0])      # → S
print(status_raw[-1])     # → E
print(status_raw[7:10])   # → 503
print(status_raw[:6])     # → STATUS
print(status_raw[-11:])   # → UNAVAILABLE
print(status_raw[::-1][:5])  # → ELBAL   (a step of -1 reverses the text)

# -------------------- Example 2 --------------------
code = "503"
print(code[1:100])   # → 03   (the slice simply stops at the end)
try:
    print(code[10])
except IndexError as error:
    print("IndexError:", error)
# → IndexError: string index out of range

# -------------------- Example 3 --------------------
label = "  Save  "
label.strip()              # the result is thrown away!
print(repr(label))         # → '  Save  '

label = label.strip()      # correct: we keep the result
print(repr(label))         # → 'Save'

try:
    label[0] = "s"
except TypeError as error:
    print("TypeError:", error)
# → TypeError: 'str' object does not support item assignment

# -------------------- Example 4 --------------------
header = "Authorization: Bearer abc.def.ghi"
scheme, token = header.split(": ", 1)[1].split(" ", 1)
print(scheme, "|", token)                 # → Bearer | abc.def.ghi

url = "https://staging.qualiadept.eu/api/v1/orders?page=2"
print(url.startswith("https://"))         # → True
print(url.split("?")[0].rstrip("/").split("/")[-1])   # → orders

log = "INFO ok\nERROR db timeout\nINFO ok\nERROR 503"
print(log.count("ERROR"))                 # → 2
print(", ".join(["smoke", "api", "ui"]))  # → smoke, api, ui

# -------------------- Example 5 --------------------
env = "staging"
user_id = 9481
test_run_id = "RUN-2026-X"

target_url = f"https://{env}.qualiadept.eu/api/users/{user_id}/orders"
log_entry = f"[{test_run_id}] Sending request to {target_url}"
print(log_entry)
# → [RUN-2026-X] Sending request to https://staging.qualiadept.eu/api/users/9481/orders

# -------------------- Example 6 --------------------
response_time = 0.42567
pass_rate = 0.873
print(f"{response_time:.2f}s | {response_time * 1000:.0f} ms")   # → 0.43s | 426 ms
print(f"Pass rate: {pass_rate:.1%}")                             # → Pass rate: 87.3%
print(f"TC-{7:03d} | {'PASS':<6}| {1450.5:,.2f} RON")            # → TC-007 | PASS  | 1,450.50 RON

status = 503
print(f"{status=}")       # → status=503   (the "debug" form, since Python 3.8)

# -------------------- Example 7 --------------------
raw_dom_text = "   \n Total Plată: $1,450.00 RON \t "

trimmed = raw_dom_text.strip()
print(repr(trimmed))      # → 'Total Plată: $1,450.00 RON'

numeric_part = trimmed.replace("Total Plată: $", "").replace(" RON", "").replace(",", "")
print(float(numeric_part))   # → 1450.0

print(trimmed.split(": "))   # → ['Total Plată', '$1,450.00 RON']

# -------------------- Example 8 --------------------
name = "Ștefan Țăranu"
print(len(name))                   # → 13   (characters)
print(len(name.encode("utf-8")))   # → 16   (bytes: Ș, Ț and ă take 2 each)

# -------------------- Example 9 --------------------
import unicodedata

name = "Ștefan Țăranu"

# 1. Ș with a comma below (correct) vs. Ş with a cedilla (old, from 1990s encodings)
print("Ș" == "Ş")                  # → False
print(unicodedata.name("Ș"))       # → LATIN CAPITAL LETTER S WITH COMMA BELOW
print(unicodedata.name("Ş"))       # → LATIN CAPITAL LETTER S WITH CEDILLA

# 2. The same letter, two representations: precomposed (NFC) vs. letter + mark (NFD)
decomposed = unicodedata.normalize("NFD", name)
print(len(decomposed), decomposed == name)                   # → 16 False
print(unicodedata.normalize("NFC", decomposed) == name)      # → True

# 3. The non-breaking space from HTML (&nbsp;)
dom_value = "100\u00a0RON"
print(dom_value == "100 RON", repr(dom_value))               # → False '100\xa0RON'
print(dom_value.replace("\u00a0", " ") == "100 RON")         # → True
