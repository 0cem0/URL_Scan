> 🇫🇷 *Pour la version française du README, cliquez [ici](README.fr.md).*

# URL_Scan

A lightweight Python script to parse a list of domains, check their HTTP status codes, and export the results into a JSON file.

## Features

* **URL Formatting:** Automatically formats inputs into valid `https://` URLs using list comprehension.
* **HTTP Inspection:** Fetches the HTTP `status_code` and the `Server` header for each domain.
* **Error Handling:** Gracefully handles network errors and timeouts using `requests.exceptions.RequestException`.
* **Data Export:** Exports structured scan results into `resultats_scan.json`.

## Installation & Usage

```bash
# Clone the repository
git clone [https://github.com/0cem0/URL_Scan.git](https://github.com/0cem0/URL_Scan.git)
cd URL_Scan

# Install dependencies
pip install requests

# Run the script
python script.py
