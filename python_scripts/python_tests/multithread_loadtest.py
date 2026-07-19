import requests
from concurrent.futures import ThreadPoolExecutor

URL = "https://example.com"

TOTAL_REQUESTS = 500

def send_request(_):
    try:
        response = requests.get(URL, timeout=5)
        return response.status_code
    except:
        return 500

with ThreadPoolExecutor(max_workers=100) as executor:
    results = list(executor.map(send_request, range(TOTAL_REQUESTS)))

print("Total:", len(results))
print("Success:", results.count(200))
print("Failed:", len(results)-results.count(200))