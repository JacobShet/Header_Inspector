import requests
import json

# Store common caching headers to check for presence
caching_headers = [
    "Cache-Control",
    "Expires",
    "ETag",
    "Last-Modified",
    "Age",
    "Vary",
    "Pragma",
    "CF-Cache-Status"
]

# Store common rate-limit headers to check for them specifically later.
rate_limit_headers = [
    "X-RateLimit-Limit",
    "X-RateLimit-Remaining",
    "X-RateLimit-Reset",
    "RateLimit-Limit",
    "RateLimit-Remaining",
    "RateLimit-Reset",
    "Retry-After"
]

# Get /posts/1
response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
# Check for present caching headers
caching_header = False
for header in caching_headers:
    value = response.headers.get(header)
    if value:
        caching_header = True
        break

print("=== GET /posts/1 ===")
print(f"Content-Type: {response.headers['Content-Type']}")
print(f"Content-Length: {response.headers.get('Content-Length', 'Not Specified')}")
if caching_header:
    print("Caching Headers: Present")
else:
    print("Caching Headers: Not Present")
# Check which rate-limit headers are present
print("Rate-Limiting Headers:")
for header in rate_limit_headers:
    value = response.headers.get(header)
    if value:
        print(f"{header}: {value}")

print(f"Total Number of Response Headers: {len(response.headers)}")
print("=" * 60)


# Get /users/1
response = requests.get("https://jsonplaceholder.typicode.com/users/1")
caching_header = False
for header in caching_headers:
    value = response.headers.get(header)
    if value:
        caching_header = True
        break
print("\n=== GET /users/1 ===")
print(f"Content-Type: {response.headers['Content-Type']}")
print(f"Content-Length: {response.headers.get('Content-Length', 'Not Specified')}")
if caching_header:
    print("Caching Headers: Present")
else:
    print("Caching Headers: Not Present")
print("Rate-Limiting Headers:")
for header in rate_limit_headers:
    value = response.headers.get(header)
    if value:
        print(f"{header}: {value}")

print(f"Total Number of Response Headers: {len(response.headers)}")
print("=" * 60)


# Get httpbin.org/get
response = requests.get("https://httpbin.org/get")
caching_header = False
for header in caching_headers:
    value = response.headers.get(header)
    if value:
        caching_header = True
        break

print("\n=== GET httpbin.org/get ===")
print(f"Content-Type: {response.headers['Content-Type']}")
print(f"Content-Length: {response.headers.get('Content-Length', 'Not Specified')}")
if caching_header:
    print("Caching Headers: Present")
else:
    print("Caching Headers: Not Present")
print("Rate-Limiting Headers:")
for header in rate_limit_headers:
    value = response.headers.get(header)
    if value:
        print(f"{header}: {value}")

print(f"Total Number of Response Headers: {len(response.headers)}")
print("=" * 60)


response = requests.post(
    "https://httpbin.org/post",
    json={"body": "Testing custom headers"},
    headers={"X-Student-Name": "Jacob Shetrompf"}
)
print("\nhttpbin response:")
print(json.dumps(response.json(), indent=2))

