import re

TOKEN_PATTERN = re.compile(r"\[AUTH-TOKEN:\s*([A-Z0-9-]+)\]")

def extract_auth_token(email_body: str):
    match = TOKEN_PATTERN.search(email_body)
    return match.group(1) if match else None

print(extract_auth_token("Code: [AUTH-TOKEN: 894-321-AB] valid for 15 minutes."))   # → 894-321-AB
