import requests
import time

URL = "https://example.com"

TIMES = []

for i in range(20):

    start = time.time()

    requests.get(URL)

    end = time.time()

    TIMES.append((end-start)*1000)

print("Average Latency:", sum(TIMES)/len(TIMES))
print("Maximum:", max(TIMES))
print("Minimum:", min(TIMES))