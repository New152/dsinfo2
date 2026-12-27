# Journal de bord — Projet DS2 (Fiches Medicaments openFDA)

**Repartition (a completer avec vos vrais prenoms) :**
- [Prenom 1] : `donnees.py` (lecture/ecriture `data.json` et export `medicaments.csv`).
- [Prenom 2] : `api.py` (appels openFDA, gestion du 404 et extraction des champs).
- [Prenom 3] : `produit.py` (menu, recherche locale, filtre par voie, statistiques, suppression).
- [Prenom 4] : tests de robustesse, `README.md`, captures Git et remise Classroom.

**Difficultes rencontrees (message / probleme -> cause -> solution) :**
- Difficulte 1 : HTTP `404` sur une faute de frappe (ex. `treamadole`) ou un nom francais (`Doliprane`) -> openFDA ne trouve pas la fiche et renvoie 404 au lieu de 200 -> test explicite `if reponse.status_code == 404:` pour afficher « Medicament introuvable dans openFDA. » sans planter.
- Difficulte 2 : `KeyError` / `IndexError` sur les champs de `openfda` -> certaines fiches n'ont pas `purpose` ou `brand_name`, et les valeurs sont des listes -> creation de la petite fonction `premier_element(dictionnaire, cle, defaut)` avec `.get()`.
- Difficulte 3 : `ValueError` quand l'utilisateur tape du texte a la place d'un numero -> `input()` renvoie une chaine -> utilisation de la fonction `lire_nombre()` avec `while True` et `try / except ValueError`.

**Choix techniques :**
- **Organisation en 3 modules** : `donnees.py` (fichiers), `api.py` (web), `produit.py` (menu), comme vu dans l'Atelier Modules & API.
- **Format JSON (+ bonus export CSV)** : JSON conserve les fiches retournees par l'API ; `medicaments.csv` permet d'ouvrir facilement le tableau dans Excel.
- **API choisie : openFDA** : gratuite, sans cle API, originale par rapport aux projets classiques (meteo, livres), et tres utile pour montrer le cas `404`.

**Ce que nous ajouterions avec plus de temps :**
- Une interface graphique simple (Tkinter) ou une mini page web locale.
- La sauvegarde d'un champ personnel (notes, posologie, date d'expiration).
- La gestion de plusieurs API pour supporter aussi les noms francais des medicaments.
