# Python Domain Status Scanner

Mini-script en Python pour parser une liste de domaines, vérifier leur statut HTTP et exporter les résultats au format JSON.

## Fonctionnalités

- Formatting automatique des URLs en `https://` via list comprehension.
- Récupération du `status_code` et de l'en-tête `Server`.
- Gestion des erreurs et des timeouts (`requests.exceptions.RequestException`).
- Export des données dans `resultats_scan.json`.

## Utilisation

```bash
pip install requests
python script.py
