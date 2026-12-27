import csv
import json

FICHIER = "data.json"
FICHIER_CSV = "medicaments.csv"
COLONNES = ["marque", "nom_generique", "fabricant", "voie", "usage"]


def charger():
    try:
        with open(FICHIER, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Attention : fichier data.json invalide, on repart d'une liste vide.")
        return []


def sauvegarder(medicaments):
    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump(medicaments, f, ensure_ascii=False, indent=2)


def exporter_csv(medicaments, nom_fichier=FICHIER_CSV):
    with open(nom_fichier, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLONNES)
        writer.writeheader()
        for med in medicaments:
            writer.writerow({
                "marque": med.get("marque", "Inconnu"),
                "nom_generique": med.get("nom_generique", "Inconnu"),
                "fabricant": med.get("fabricant", "Inconnu"),
                "voie": med.get("voie", "Inconnue"),
                "usage": med.get("usage", "Non precise"),
            })
