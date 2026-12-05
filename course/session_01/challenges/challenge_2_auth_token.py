# Starter code
import re

def extract_auth_token(email_body: str):
    # Look for the [AUTH-TOKEN: ...] pattern and return only the code inside
    pass

# Verification tests:
# # Verification tests – Challenge 2
# body = "Activează contul tău folosind codul de securitate: [AUTH-TOKEN: 894-321-AB] valabil 15 minute."
# assert extract_auth_token(body) == "894-321-AB"
# assert extract_auth_token("[AUTH-TOKEN:   777-000-ZZ]") == "777-000-ZZ"
# assert extract_auth_token("Welcome! No code needed.") is None
# assert extract_auth_token("[AUTH-TOKEN: 111-222-AA] and [AUTH-TOKEN: 333-444-BB]") == "111-222-AA"
# print("Challenge 2: all tests passed")   # → Challenge 2: all tests passed
