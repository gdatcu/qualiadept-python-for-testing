"""Text parsers from Session 1: cart price, auth token, server log."""
import re


PRICE_RO = re.compile(r"(\d{1,3}(?:\.\d{3})*|\d+),(\d{2})")

def parse_cart_price(raw_text: str) -> float:
    text = raw_text.replace("\u00a0", " ").strip()
    match = PRICE_RO.search(text)
    if match is None:
        raise ValueError(f"No price found in the text {raw_text!r}")
    integer_part = match.group(1).replace(".", "")
    return float(f"{integer_part}.{match.group(2)}")


TOKEN_PATTERN = re.compile(r"\[AUTH-TOKEN:\s*([A-Z0-9-]+)\]")

def extract_auth_token(email_body: str):
    match = TOKEN_PATTERN.search(email_body)
    return match.group(1) if match else None


LOG_PATTERN = re.compile(
    r"^(?P<date>\d{4}-\d{2}-\d{2}) (?P<time>\d{2}:\d{2}:\d{2}),\d{3} "
    r"(?P<level>[A-Z]+) \[(?P<service>[\w-]+)\] "
    r"HTTP (?P<status>\d{3}) (?P<method>GET|POST|PUT|PATCH|DELETE) (?P<path>\S+) "
    r"took (?P<ms>\d+)ms"
)

def parse_log_line(line: str):
    match = LOG_PATTERN.match(line.strip())
    if match is None:
        return None
    return {
        "level": match["level"],
        "status": int(match["status"]),
        "method": match["method"],
        "path": match["path"],
        "ms": int(match["ms"]),
    }

def summarize_log(text: str) -> dict:
    requests_count = server_errors = invalid_lines = 0
    slowest = None
    for line in text.splitlines():
        if not line.strip():
            continue
        entry = parse_log_line(line)
        if entry is None:
            invalid_lines += 1
            continue
        requests_count += 1
        if entry["status"] >= 500:
            server_errors += 1
        if slowest is None or entry["ms"] > slowest["ms"]:
            slowest = {"path": entry["path"], "ms": entry["ms"]}
    return {"requests": requests_count, "server_errors": server_errors,
            "slowest": slowest, "invalid_lines": invalid_lines}
