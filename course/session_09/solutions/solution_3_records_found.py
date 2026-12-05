import re


def records_found(text):
    t = text.strip()
    if re.fullmatch(r"No Records? Found", t, re.IGNORECASE):
        return 0
    m = re.fullmatch(r"\((\d+)\) Records? Found", t, re.IGNORECASE)
    if not m:
        raise ValueError(f"unexpected text: {text!r}")
    return int(m.group(1))
