# Test data for Challenge 3
SERVER_LOG = """\
2026-10-11 14:03:21,118 INFO [order-service] HTTP 200 GET /api/v1/orders took 182ms req_id=a1
2026-10-11 14:03:22,904 INFO [order-service] HTTP 201 POST /api/v1/orders took 410ms req_id=a2
2026-10-11 14:03:25,377 WARN [order-service] HTTP 404 GET /api/v1/orders/999 took 35ms req_id=a3
2026-10-11 14:03:27,512 ERROR [order-service] HTTP 503 POST /api/v1/orders took 2350ms req_id=a4
### heartbeat ok ###
2026-10-11 14:03:29,006 INFO [order-service] HTTP 200 GET /api/v1/orders/12 took 97ms req_id=a5
2026-10-11 14:03:31,640 ERROR [order-service] HTTP 500 DELETE /api/v1/orders/12 took 1210ms req_id=a6
"""

import re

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

print(summarize_log("2026-10-11 14:03:27,512 ERROR [order-service] HTTP 503 POST /api/v1/orders took 2350ms"))
# → {'requests': 1, 'server_errors': 1, 'slowest': {'path': '/api/v1/orders', 'ms': 2350}, 'invalid_lines': 0}
