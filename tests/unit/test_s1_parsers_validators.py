"""Session 1 – parsers and validators (moved from the challenges into src/qa_utils)."""
from qa_utils.text_parsers import *  # noqa: F401,F403
from qa_utils.validators import *  # noqa: F401,F403

SERVER_LOG = """\
2026-10-11 14:03:21,118 INFO [order-service] HTTP 200 GET /api/v1/orders took 182ms req_id=a1
2026-10-11 14:03:22,904 INFO [order-service] HTTP 201 POST /api/v1/orders took 410ms req_id=a2
2026-10-11 14:03:25,377 WARN [order-service] HTTP 404 GET /api/v1/orders/999 took 35ms req_id=a3
2026-10-11 14:03:27,512 ERROR [order-service] HTTP 503 POST /api/v1/orders took 2350ms req_id=a4
### heartbeat ok ###
2026-10-11 14:03:29,006 INFO [order-service] HTTP 200 GET /api/v1/orders/12 took 97ms req_id=a5
2026-10-11 14:03:31,640 ERROR [order-service] HTTP 500 DELETE /api/v1/orders/12 took 1210ms req_id=a6
"""


def test_challenge_1():
    # Verification tests – Challenge 1
    assert parse_cart_price(" Preț Total: 2.450,50 RON \n") == 2450.5
    assert parse_cart_price("Preț Total: 99,90 RON") == 99.9
    assert parse_cart_price("Preț Total:\u00a01.234.567,00\u00a0RON") == 1234567.0
    try:
        parse_cart_price("Coșul este gol")
        raise AssertionError("ValueError was expected")
    except ValueError:
        pass

def test_challenge_2():
    # Verification tests – Challenge 2
    body = "Activează contul tău folosind codul de securitate: [AUTH-TOKEN: 894-321-AB] valabil 15 minute."
    assert extract_auth_token(body) == "894-321-AB"
    assert extract_auth_token("[AUTH-TOKEN:   777-000-ZZ]") == "777-000-ZZ"
    assert extract_auth_token("Welcome! No code needed.") is None
    assert extract_auth_token("[AUTH-TOKEN: 111-222-AA] and [AUTH-TOKEN: 333-444-BB]") == "111-222-AA"

def test_challenge_3():
    # Verification tests – Challenge 3
    summary = summarize_log(SERVER_LOG)
    assert summary["requests"] == 6
    assert summary["server_errors"] == 2
    assert summary["slowest"] == {"path": "/api/v1/orders", "ms": 2350}
    assert summary["invalid_lines"] == 1
    assert parse_log_line("### heartbeat ok ###") is None
    assert parse_log_line(SERVER_LOG.splitlines()[0])["status"] == 200

def test_challenge_4():
    # Verification tests – Challenge 4
    assert is_valid_email("ana.pop@qualiadept.eu")
    assert not is_valid_email("ana@@qualiadept.eu")
    assert not is_valid_email("ana.pop@qualiadept")
    valid = make_test_cnp(2, 1, 2, 28, "12", 7)
    assert valid == "2010228120079" and is_valid_cnp(valid)
    assert not is_valid_cnp(valid[:12] + "0")                    # wrong check digit
    assert not is_valid_cnp(make_test_cnp(1, 85, 4, 31, "40", 1))  # 31 April does not exist
    assert not is_valid_cnp(make_test_cnp(1, 85, 4, 30, "49", 1))  # non-existent county
    assert not is_valid_cnp("19005154012")                       # too short
    assert cnp_control_digit("190051540003") == 1                # remainder 10 becomes 1

