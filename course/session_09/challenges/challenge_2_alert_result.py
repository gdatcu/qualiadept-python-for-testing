# Starter code – Challenge 2
def parse_alert_result(text):
    """The text of p#result -> {'type': ..., 'value': ...}."""
    pass

# Verification tests:
# # Verification tests – Challenge 2
# assert parse_alert_result("You successfully clicked an alert") == {"type": "alert", "value": None}
# assert parse_alert_result("You clicked: Ok") == {"type": "confirm", "value": True}
# assert parse_alert_result(" You clicked: Cancel \n") == {"type": "confirm", "value": False}
# assert parse_alert_result("You entered: QualiAdept") == {"type": "prompt", "value": "QualiAdept"}
# assert parse_alert_result("You entered: Ana Pop") == {"type": "prompt", "value": "Ana Pop"}
# assert parse_alert_result("You entered:") == {"type": "prompt", "value": ""}
# for bad in ["You clicked: Maybe", "", "Hello World!"]:
#     try:
#         parse_alert_result(bad)
#         raise AssertionError(f"ValueError was expected for {bad!r}")
#     except ValueError:
#         pass
# print("Challenge 2: all tests passed")   # → Challenge 2: all tests passed
