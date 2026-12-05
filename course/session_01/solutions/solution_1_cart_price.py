import re

PRICE_RO = re.compile(r"(\d{1,3}(?:\.\d{3})*|\d+),(\d{2})")

def parse_cart_price(raw_text: str) -> float:
    text = raw_text.replace("\u00a0", " ").strip()
    match = PRICE_RO.search(text)
    if match is None:
        raise ValueError(f"No price found in the text {raw_text!r}")
    integer_part = match.group(1).replace(".", "")
    return float(f"{integer_part}.{match.group(2)}")

print(parse_cart_price(" Preț Total: 2.450,50 RON \n"))   # → 2450.5
