# Requires: pip install requests and an internet connection
# Checking an API endpoint (requires an internet connection and the requests library)
import requests

response = requests.get("https://api.github.com")
assert response.status_code == 200
print("The API responds correctly!")
