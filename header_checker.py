import ssl
import urllib.request

context = ssl._create_unverified_context()
url = "https://google.com"
response = urllib.request.urlopen(url, context=context)
headers = response.headers

security_headers = [
    "Strict-Transport-Security",
    "X-Frame-Options",
    "Content-Security-Policy",
]

print(f"Checking security headers for {url}...\n")

for h in security_headers:
  if h in headers:
    print(f"[PASS] {h} is enabled")
  else:
    print(f"[MISSING] {h} is not set")
