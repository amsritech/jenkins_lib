import requests

URL = "https://example.com/health"

response = requests.get(URL)

if response.status_code == 200:
    print("Healthy")
else:
    print("Unhealthy")