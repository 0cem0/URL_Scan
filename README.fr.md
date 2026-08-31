> 🇬🇧 *For the English version of the README, click [here](README.md).*

# URL_Scan

Mini-script en Python pour parser une liste de domaines, vérifier leur statut HTTP et exporter les résultats au format JSON.

## Fonctionnalités

- Formatting automatique des URLs en `https://` via list comprehension.
- Récupération du `status_code` et de l'en-tête `Server`.
- Gestion des erreurs et des timeouts (`requests.exceptions.RequestException`).
- Export des données dans `resultats_scan.json`.

## Installation & Lancement

```bash
# Cloner le repo
git clone [https://github.com/0cem0/URL_Scan.git](https://github.com/0cem0/URL_Scan.git)
cd URL_Scan

# Installer la dépendance
pip install requests

# Lancer le script
python script.py
