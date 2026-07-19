import requests
import time

url = "https://example.com"
start = time.perf_counter()

try:
    response = requests.get(url, timeout=5)
    end = time.perf_counter()
    
    print("Status:", response.status_code)
    print("Time Taken:", f"{end - start:.4f} seconds")
except requests.exceptions.RequestException as e:
    print(f"Request failed: {e}")
