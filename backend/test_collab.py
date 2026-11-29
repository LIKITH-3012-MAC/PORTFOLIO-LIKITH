import os
import requests

url = "https://portfolio-likith.onrender.com/api/admin/collabs"
admin_token = os.getenv("ADMIN_TOKEN", "").strip()

if not admin_token:
    raise SystemExit("Set ADMIN_TOKEN in the local environment before running this admin check.")

headers = {"x-admin-token": admin_token}

try:
    response = requests.get(url, headers=headers, timeout=15)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
except requests.RequestException as exc:
    print(f"Request failed: {exc}")
