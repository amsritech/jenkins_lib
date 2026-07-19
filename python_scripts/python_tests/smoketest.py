import requests
import sys

URL = "https://example.com"

try:
    response = requests.get(URL, timeout=5)

    if response.status_code == 200:
        print("Smoke Test Passed")
        sys.exit(0)
    else:
        print("Smoke Test Failed")
        sys.exit(1)

except Exception as e:
    print(e)
    sys.exit(1)