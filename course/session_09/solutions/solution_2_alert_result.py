import re


def parse_alert_result(text):
    t = text.strip()
    if t == "You successfully clicked an alert":
        return {"type": "alert", "value": None}
    m = re.fullmatch(r"You clicked: (Ok|Cancel)", t)
    if m:
        return {"type": "confirm", "value": m.group(1) == "Ok"}
    m = re.fullmatch(r"You entered: ?(.*)", t, re.DOTALL)
    if m:
        return {"type": "prompt", "value": m.group(1)}
    raise ValueError(f"unknown result: {text!r}")
