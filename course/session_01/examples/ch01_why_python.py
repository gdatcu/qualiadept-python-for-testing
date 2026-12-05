"""Session 1 – the examples from Chapter 1 (run and verified)."""

# -------------------- Example 1 --------------------
import dis

def is_success(status):
    return 200 <= status < 300

dis.dis(is_success)  # prints the bytecode instructions of the function
print(is_success(201))  # → True

# -------------------- Example 2 --------------------
status = 503
if status >= 500:
    print("Server error")            # part of the if block
    print("Sending an alert to Slack")
print("End of the check")            # always runs, not part of the if
# → Server error
# → Sending an alert to Slack
# → End of the check
