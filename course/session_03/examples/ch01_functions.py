"""Session 3 – the examples from Chapter 1 (run and verified)."""

# -------------------- Example 1 --------------------
def assert_response_sla(duration_seconds: float, max_threshold: float = 1.0) -> None:
    """Checks whether a request's duration meets the performance SLA."""
    assert duration_seconds <= max_threshold, (
        f"SLA exceeded! The response took {duration_seconds:.2f}s "
        f"(allowed limit: {max_threshold:.2f}s)"
    )

assert_response_sla(0.42)           # uses the default threshold of 1.0 s
assert_response_sla(1.85, 2.0)      # overrides the threshold to 2.0 s
try:
    assert_response_sla(1.20)
except AssertionError as e:
    print(e)    # → SLA exceeded! The response took 1.20s (allowed limit: 1.00s)

# -------------------- Example 2 --------------------
def status_text_print(code):
    print(f"HTTP {code}")

def status_text_return(code):
    return f"HTTP {code}"

result = status_text_print(404)           # → HTTP 404
print(result)                             # → None
print(status_text_return(404) == "HTTP 404")   # → True

# -------------------- Example 3 --------------------
def build_auth_header(token: str, token_type: str = "Bearer", prefix_env: str = "PROD") -> dict:
    return {"Authorization": f"{token_type} {token}", "X-Environment-Tag": prefix_env}

# 1. Positional call (order matters)
print(build_auth_header("xyz-secret-token", "ApiKey", "STAGING"))
# → {'Authorization': 'ApiKey xyz-secret-token', 'X-Environment-Tag': 'STAGING'}

# 2. Call by name (readable; order no longer matters)
print(build_auth_header(prefix_env="DEV", token="abc-admin-key"))
# → {'Authorization': 'Bearer abc-admin-key', 'X-Environment-Tag': 'DEV'}

# 3. Default values
print(build_auth_header("standard-token"))
# → {'Authorization': 'Bearer standard-token', 'X-Environment-Tag': 'PROD'}

# 4. A missing required parameter
try:
    build_auth_header(prefix_env="DEV")
except TypeError as e:
    print("TypeError:", e)   # → TypeError: build_auth_header() missing 1 required positional argument: 'token'

# -------------------- Example 4 --------------------
def create_order(cart_id: str, *, apply_discount: bool = False, express: bool = False) -> str:
    return f"{cart_id}: discount={apply_discount}, express={express}"

print(create_order("cart_99", apply_discount=True))   # → cart_99: discount=True, express=False
try:
    create_order("cart_99", True, False)               # "anonymous" booleans: not allowed
except TypeError as e:
    print("TypeError:", e)   # → TypeError: create_order() takes 1 positional argument but 3 were given

# -------------------- Example 5 --------------------
# ❌ WRONG: every test pollutes the same shared list!
def register_test_log(message: str, log_collector: list = []) -> list:
    log_collector.append(message)
    return log_collector

test_1_logs = register_test_log("Error at step 1: button unavailable")
print(test_1_logs)   # → ['Error at step 1: button unavailable']

test_2_logs = register_test_log("Error at step 2: API timeout")
print(test_2_logs)   # → ['Error at step 1: button unavailable', 'Error at step 2: API timeout']
print(test_1_logs is test_2_logs)   # → True

# -------------------- Example 6 --------------------
# ✅ CORRECT: None as a sentinel, the list is created on every call
def register_test_log(message: str, log_collector: list | None = None) -> list:
    if log_collector is None:
        log_collector = []
    log_collector.append(message)
    return log_collector

print(register_test_log("Error at step 1: button unavailable"))   # → ['Error at step 1: button unavailable']
print(register_test_log("Error at step 2: API timeout"))          # → ['Error at step 2: API timeout']

# -------------------- Example 7 --------------------
def assert_all_tags_present(page_title: str, *required_tags: str) -> bool:
    print(f"Checking page '{page_title}' for the tags: {required_tags}")
    for tag in required_tags:
        assert len(tag) > 0, "A tag cannot be empty!"
    return True

assert_all_tags_present("Payment Page", "checkout", "payment", "v2")
# → Checking page 'Payment Page' for the tags: ('checkout', 'payment', 'v2')

def build_request_payload(endpoint: str, **custom_fields) -> dict:
    payload = {"target": endpoint, "timestamp_utc": "2026-10-31T20:00:00Z", "client": "QA_Automation_Core"}
    payload.update(custom_fields)          # custom_fields is a dictionary
    return payload

print(build_request_payload("/api/users", username="alex_qa", role="admin", quota_limit=500))
# → {'target': '/api/users', 'timestamp_utc': '2026-10-31T20:00:00Z', 'client': 'QA_Automation_Core', 'username': 'alex_qa', 'role': 'admin', 'quota_limit': 500}

# -------------------- Example 8 --------------------
def build_auth_header(token: str, token_type: str = "Bearer", prefix_env: str = "PROD") -> dict:
    return {"Authorization": f"{token_type} {token}", "X-Environment-Tag": prefix_env}

test_data = {"token": "t-123", "prefix_env": "UAT"}
print(build_auth_header(**test_data))
# → {'Authorization': 'Bearer t-123', 'X-Environment-Tag': 'UAT'}

codes = [200, 201, 204]
print(max(*codes), min(codes))   # → 204 200

# -------------------- Example 9 --------------------
def validate_password(password: str) -> tuple[bool, str]:
    if not password:
        return False, "the password is empty"
    if len(password) < 8:
        return False, "the password has fewer than 8 characters"
    if not any(ch.isdigit() for ch in password):
        return False, "the password contains no digit"
    return True, "ok"

for p in ["", "abc", "abcdefgh", "abcdefg1"]:
    valid, reason = validate_password(p)
    print(f"{p!r:<12} {valid!s:<5} {reason}")
# → ''           False the password is empty
# → 'abc'        False the password has fewer than 8 characters
# → 'abcdefgh'   False the password contains no digit
# → 'abcdefg1'   True  ok

# -------------------- Example 10 --------------------
ENV = "staging"                        # global

def base_url():
    prefix = "https://"                # local
    return f"{prefix}{ENV}.qualiadept.eu"

print(base_url())                      # → https://staging.qualiadept.eu
try:
    print(prefix)
except NameError as e:
    print("NameError:", e)             # → NameError: name 'prefix' is not defined

# -------------------- Example 11 --------------------
def parse_http_codes(raw_codes: list[int | str]) -> dict[str, int]:
    """Turns a mixed list of HTTP codes into a statistical report."""
    summary = {"success": 0, "client_error": 0, "server_error": 0}
    for item in raw_codes:
        code = int(item)
        if 200 <= code < 300:
            summary["success"] += 1
        elif 400 <= code < 500:
            summary["client_error"] += 1
        elif code >= 500:
            summary["server_error"] += 1
    return summary

print(parse_http_codes([200, "201", 404, "503", 500]))
# → {'success': 2, 'client_error': 1, 'server_error': 2}

# Python does NOT check types at runtime: the annotation is only a promise.
# A tuple instead of a list works without any error:
print(parse_http_codes(("200", 500)))
# → {'success': 1, 'client_error': 0, 'server_error': 1}

# The annotations can be read from code (that is how the IDE and mypy use them)
from typing import get_type_hints
print(get_type_hints(parse_http_codes)["return"])   # → dict[str, int]
