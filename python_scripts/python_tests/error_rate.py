import requests

urls = [
    "https://example.com",
    "https://example.com/login",
    "https://example.com/products"
]

total = len(urls)
errors = 0

for url in urls:
    response = requests.get(url)

    if response.status_code >= 400:
        errors += 1

error_rate = (errors / total) * 100

print(f"Total Requests : {total}")
print(f"Failed Requests: {errors}")
print(f"Error Rate     : {error_rate:.2f}%")
