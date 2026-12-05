"""Session 3 – the examples from Chapter 5 (run and verified)."""

# -------------------- Example 1 --------------------
import json

def load_config_ai(text):
    try:
        return json.loads(text)
    except Exception:
        pass                         # ❌ the error disappears, the function returns None

def load_config_safe(text):
    try:
        return json.loads(text)
    except json.JSONDecodeError as err:
        raise ValueError(f"The configuration is not valid JSON: {err.msg} (line {err.lineno})") from err

print(load_config_ai("{timeout: 5}"))          # → None
try:
    load_config_safe("{timeout: 5}")
except ValueError as e:
    print(e)    # → The configuration is not valid JSON: Expecting property name enclosed in double quotes (line 1)

# -------------------- Example 2 --------------------
from pathlib import Path

ai_path = Path("C:/Users/tester/Documents/data.json")
print(ai_path.exists())                      # → False
good_path = Path("data") / "data.json"        # relative to the project (anchored with __file__ in the real file)
print(good_path.as_posix())                  # → data/data.json
