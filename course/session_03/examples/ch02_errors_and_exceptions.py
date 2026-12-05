"""Session 3 – the examples from Chapter 2 (run and verified)."""

# -------------------- Example 1 --------------------
for exc in (KeyError, IndexError, ValueError, FileNotFoundError, TimeoutError, AssertionError):
    parents = exc.mro()[1:-1]          # the chain of parent classes, without `object`
    print(f"{exc.__name__:<18} ->", " -> ".join(c.__name__ for c in parents))
# → KeyError           -> LookupError -> Exception -> BaseException
# → IndexError         -> LookupError -> Exception -> BaseException
# → ValueError         -> Exception -> BaseException
# → FileNotFoundError  -> OSError -> Exception -> BaseException
# → TimeoutError       -> OSError -> Exception -> BaseException
# → AssertionError     -> Exception -> BaseException

# -------------------- Example 2 --------------------
def check_total(response):
    try:
        assert response["total"] > 0, "the total must be positive"
        return "PASS"
    except:                      # ❌ catches ANYTHING, including the failed assertion
        return "PASS"            #    (this is what code generated "so it doesn't crash" looks like)

print(check_total({"total": -50}))      # → PASS
print(check_total({}))                  # → PASS

# -------------------- Example 3 --------------------
class FakeApiClient:
    """A simulated client: returns responses prepared in advance, without a network."""
    def __init__(self, responses):
        self.responses = responses
    def get_user(self, user_id):
        return self.responses[user_id]

def fetch_user_balance_safe(api_client, user_id: int) -> float:
    try:
        response = api_client.get_user(user_id)            # 1. the risky block
        balance = float(response["account"]["balance"])
    except KeyError as err:                                # 2. a field missing from the JSON
        print(f"[API SCHEMA ERROR] The field {err} is missing from the response!")
        raise
    except ValueError as err:                              # 3. a failed conversion
        print(f"[FORMAT ERROR] The balance cannot be converted to a number: {err}")
        return 0.0
    else:                                                  # 4. ONLY if no exception occurred
        print(f"[SUCCESS] The balance of user {user_id} was validated: {balance} RON")
        return balance
    finally:                                               # 5. ALWAYS
        print(f"[CLEANUP] The query for user #{user_id} was closed.")

client = FakeApiClient({
    1: {"account": {"balance": "1250.50"}},
    2: {"account": {"balance": "N/A"}},
    3: {"account": {}},
})
print(fetch_user_balance_safe(client, 1))
# → [SUCCESS] The balance of user 1 was validated: 1250.5 RON
# → [CLEANUP] The query for user #1 was closed.
# → 1250.5
print(fetch_user_balance_safe(client, 2))
# → [FORMAT ERROR] The balance cannot be converted to a number: could not convert string to float: 'N/A'
# → [CLEANUP] The query for user #2 was closed.
# → 0.0
try:
    fetch_user_balance_safe(client, 3)
except KeyError:
    print("The test fails, and the cause is clear in the log.")
# → [API SCHEMA ERROR] The field 'balance' is missing from the response!
# → [CLEANUP] The query for user #3 was closed.
# → The test fails, and the cause is clear in the log.

# -------------------- Example 4 --------------------
import traceback

def parse_quantity(raw: str) -> int:
    try:
        value = int(raw)
    except ValueError as err:
        raise ValueError(f"The cart quantity {raw!r} is not a whole number") from err
    if value <= 0:
        raise ValueError(f"The quantity must be positive, not {value}")
    return value

print(parse_quantity("3"))          # → 3
for raw in ["0", "two"]:
    try:
        parse_quantity(raw)
    except ValueError as e:
        tb = "".join(traceback.format_exception(e))
        print("ValueError:", e)
        print("   the traceback keeps the original cause:", "direct cause" in tb)
# → ValueError: The quantity must be positive, not 0
# →    the traceback keeps the original cause: False
# → ValueError: The cart quantity 'two' is not a whole number
# →    the traceback keeps the original cause: True

# -------------------- Example 5 --------------------
class AutomationFrameworkError(Exception):
    """The base of all errors in the test framework."""

class TestDataCorruptedError(AutomationFrameworkError):
    """The test data read from a file or from the database is invalid."""

class EnvironmentUnavailableError(AutomationFrameworkError):
    """The test environment is not responding (502/503/504): not an application defect."""

def verify_test_environment(status_code: int) -> None:
    if status_code in (502, 503, 504):
        raise EnvironmentUnavailableError(
            f"The UAT environment is unavailable (HTTP {status_code}). The run was stopped."
        )

for code in (200, 503):
    try:
        verify_test_environment(code)
        print(code, "-> environment available")
    except EnvironmentUnavailableError as e:
        print(code, "->", type(e).__name__, "-", e)
    except AutomationFrameworkError:
        print(code, "-> another framework problem")
# → 200 -> environment available
# → 503 -> EnvironmentUnavailableError - The UAT environment is unavailable (HTTP 503). The run was stopped.

print(issubclass(EnvironmentUnavailableError, AutomationFrameworkError))   # → True

# -------------------- Example 6 --------------------
def call_with_retry(action, max_attempts: int = 3, retry_on=(TimeoutError, ConnectionError)):
    """Runs action(); retries ONLY on transient errors, at most max_attempts times."""
    for attempt in range(1, max_attempts + 1):
        try:
            return action()
        except retry_on as err:
            print(f"Attempt {attempt}/{max_attempts} failed: {type(err).__name__}")
            if attempt == max_attempts:
                raise
            # in a real test: time.sleep(0.5 * 2 ** (attempt - 1))   (exponential backoff)

responses = iter([TimeoutError("timeout"), ConnectionError("reset"), {"status": 200}])
def unstable_call():
    r = next(responses)
    if isinstance(r, Exception):
        raise r
    return r

print(call_with_retry(unstable_call))
# → Attempt 1/3 failed: TimeoutError
# → Attempt 2/3 failed: ConnectionError
# → {'status': 200}

def call_with_defect():
    raise KeyError("total")          # a real defect: not retried
try:
    call_with_retry(call_with_defect)
except KeyError as e:
    print("The defect surfaced immediately:", e)   # → The defect surfaced immediately: 'total'
