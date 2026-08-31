# URL Scanner - Feel free to star or fork this repo!

import json
import requests
import sys

domains = sys.argv[1:]

if not domains:
    print("Usage: python url_scanner.py <domain1> <domain2> ...")
    sys.exit()

urls = [
    d if d.startswith(("http://", "https://")) else "https://" + d
    for d in domains
]

print(f"Targets detected ({len(urls)}): {', '.join(domains)}")
user_confirmation = (
    input("Do you really want to run the scan? (y/n): ").strip().lower()
)

if user_confirmation == "y":
    print("\nStarting scan...\n")
elif user_confirmation == "n":
    print("Scan cancelled.")
    sys.exit()
else:
    print("Invalid input (please enter 'y' or 'n'). Aborting.")
    sys.exit()

scan_results = {}
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

for url in urls:
    try:
        print(f"Scanning {url}...")
        response = requests.get(url, timeout=5, headers=headers)
        status = response.status_code
        server = response.headers.get("Server", "Unknown")
    except requests.exceptions.RequestException:
        status = -1
        server = "Offline"

    scan_results[url] = {"status": status, "server": server}

with open("scan_results.json", "w", encoding="utf-8") as f:
    json.dump(scan_results, f, indent=4, ensure_ascii=False)

print("\n--- SCAN RESULTS ---")
print(json.dumps(scan_results, indent=4, ensure_ascii=False))
