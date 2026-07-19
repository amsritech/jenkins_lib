import requests
import time

urls = [
    "https://example.com",
    "https://example.com/login",
    "https://example.com/products"
]

for url in urls:
    start = time.time()
    r = requests.get(url)
    end = time.time()

    print(f"{url}")
    print(f"Status : {r.status_code}")
    print(f"Latency: {(end-start)*1000:.2f} ms")
    print("-"*40)