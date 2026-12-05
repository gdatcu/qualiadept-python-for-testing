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

# Starter code
import re

def parse_log_line(line: str):
    # Return a dictionary with the keys level, status (int), method, path, ms (int)
    # or None if the line does not follow the format
    pass

def summarize_log(text: str) -> dict:
    # Return {"requests": ..., "server_errors": ..., "slowest": {"path": ..., "ms": ...}, "invalid_lines": ...}
    pass

# Verification tests:
# # Verification tests – Challenge 3
# summary = summarize_log(SERVER_LOG)
# assert summary["requests"] == 6
# assert summary["server_errors"] == 2
# assert summary["slowest"] == {"path": "/api/v1/orders", "ms": 2350}
# assert summary["invalid_lines"] == 1
# assert parse_log_line("### heartbeat ok ###") is None
# assert parse_log_line(SERVER_LOG.splitlines()[0])["status"] == 200
# print("Challenge 3: all tests passed")   # → Challenge 3: all tests passed
