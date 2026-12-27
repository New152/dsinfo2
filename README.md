# Fiches Medicaments — openFDA (DS2 Python)

Application console en Python qui interroge l'API gratuite **openFDA**, enregistre des fiches de medicaments dans `data.json` et permet de les afficher, rechercher, filtrer, analyser et exporter en CSV.

## API utilisee
openFDA Drug Label API (gratuite, sans cle) : `https://api.fda.gov/drug/label.json`

> Note : la base openFDA est en **anglais** (ex. `Advil`, `Tylenol`, `tramadol`, `ibuprofen`, `aspirin`, `acetaminophen`). Les noms commerciaux francais comme `Doliprane` ne sont pas presents.

## Organisation des fichiers
- `donnees.py` : lecture et ecriture dans `data.json`, export dans `medicaments.csv`.
- `api.py` : appels HTTP vers openFDA (`chercher_medicament` et `chercher_par_generique`) avec gestion des erreurs reseau, statut 404 et reponses invalides.
- `produit.py` : programme principal et menu interactif.
- `data.json` : exemple de 5 fiches deja enregistrees.
- `medicaments.csv` : export CSV genere depuis `data.json`.
- `JOURNAL_DE_BORD.md` : journal de bord de l'equipe (1 page).
- `DECLARATION_IA.md` : declaration d'usage de l'IA.

## Installation
```bash
pip install requests
```

## Utilisation
```bash
python produit.py
```

## Fonctionnalites
1. Afficher les medicaments enregistres.
2. Ajouter un medicament via openFDA (recherche par marque ou nom generique, anti-doublon).
3. Chercher plusieurs fiches par nom generique et choisir laquelle ajouter.
4. Rechercher dans la collection locale (marque, generique ou fabricant).
5. Filtrer par voie d'administration (ex. `ORAL`, `TOPICAL`).
6. Afficher des statistiques (total, fabricants distincts, repartition par voie et par fabricant).
7. Supprimer une fiche.
8. Exporter la collection au format CSV (`medicaments.csv`).
9. Quitter proprement.

## Gestion des erreurs
- Absence de reseau ou delai depasse (`requests.exceptions.RequestException`).
- Medicament introuvable ou faute de frappe (statut HTTP `404`).
- Autre erreur serveur (statut different de `200`) ou JSON invalide.
- Fichier `data.json` absent au premier lancement (`FileNotFoundError`) ou corrompu (`json.JSONDecodeError`).
- Saisie invalide dans le menu ou dans les choix numeriques (`ValueError` via `lire_nombre`).

## Equipe
- [Prenom 1] : module `donnees.py` (JSON / CSV)
- [Prenom 2] : module `api.py` (openFDA)
- [Prenom 3] : module `produit.py` (menu et fonctionnalites)
- [Prenom 4] : tests, `README.md` et documentation
