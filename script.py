# Script scan url hésitez pas à star ou fork le repo

import json
import requests
import sys

# Récupération arguments
domaines = sys.argv[1:]

if not domaines:
    print("Usage : python url_scanner.py <domaine1> <domaine2> ...")
    sys.exit()

# Préparation URLs (évite les doublons http/https)
urls = [
    d if d.startswith(("http://", "https://")) else "https://" + d
    for d in domaines
]

# Confirmation utilisateur
print(f"Cibles détectées ({len(urls)}) : {', '.join(domaines)}")
user_confirmation = (
    input("Voulez-vous vraiment effectuer le scan ? (y/n) : ").strip().lower()
)

if user_confirmation == "y":
    print("\nLancement du scan...\n")
elif user_confirmation == "n":
    print("Scan annulé.")
    sys.exit()
else:
    print("Entrée invalide (veuillez entrer 'y' ou 'n'). Annulation.")
    sys.exit()

# Boucle scan
resultats_scan = {}
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

for url in urls:
    try:
        print(f"Scan de {url}...")
        response = requests.get(url, timeout=5, headers=headers)
        status = response.status_code
        serveur = response.headers.get("Server", "Inconnu")
    except requests.exceptions.RequestException:
        status = -1
        serveur = "Hors Ligne"

    resultats_scan[url] = {"status": status, "serveur": serveur}

# Sauvegarde
with open("resultats_scan.json", "w", encoding="utf-8") as f:
    json.dump(resultats_scan, f, indent=4, ensure_ascii=False)

print("\n--- RÉSULTATS DU SCAN ---")
print(json.dumps(resultats_scan, indent=4, ensure_ascii=False))
