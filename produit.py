import api
import donnees


def lire_nombre(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Ce n'est pas un nombre entier, reessayez.")


def afficher_fiche(med, numero=None):
    entete = f"{med.get('marque', 'Inconnu')} ({med.get('nom_generique', 'Inconnu')})"
    details = f"Fabricant : {med.get('fabricant', 'Inconnu')} | Voie : {med.get('voie', 'Inconnue')}"
    usage = f"Usage : {med.get('usage', 'Non precise')}"

    if numero is not None:
        print(f"{numero}. {entete}")
        print(f"   {details}")
        print(f"   {usage}")
    else:
        print(f"- {entete}")
        print(f"  {details}")
        print(f"  {usage}")


def afficher_medicaments(medicaments):
    if len(medicaments) == 0:
        print("Votre collection est vide.")
        return

    print(f"\n--- Fiches medicaments ({len(medicaments)}) ---")
    for i, med in enumerate(medicaments, start=1):
        afficher_fiche(med, i)


def deja_present(medicaments, marque):
    marque_min = marque.strip().lower()
    for med in medicaments:
        if med.get("marque", "").strip().lower() == marque_min:
            return True
    return False


def ajouter_medicament(medicaments):
    nom = input("Nom du medicament (en anglais, ex: Advil, tramadol) : ").strip()
    if nom == "":
        print("Le nom ne peut pas etre vide.")
        return

    print("Recherche dans openFDA...")
    med = api.chercher_medicament(nom)
    if med is None:
        return

    if deja_present(medicaments, med["marque"]):
        print("Ce medicament est deja enregistre :", med["marque"])
        return

    medicaments.append(med)
    donnees.sauvegarder(medicaments)
    print("Fiche ajoutee :")
    afficher_fiche(med)


def ajouter_par_generique(medicaments):
    nom = input("Nom generique (ex: ibuprofen, acetaminophen, tramadol) : ").strip()
    if nom == "":
        print("La saisie ne peut pas etre vide.")
        return

    print("Recherche dans openFDA...")
    resultats = api.chercher_par_generique(nom, limite=5)
    if len(resultats) == 0:
        return

    print("\nResultats trouves :")
    for i, med in enumerate(resultats, start=1):
        afficher_fiche(med, i)

    choix = lire_nombre("Numero de la fiche a ajouter (0 pour annuler) : ")
    if choix == 0:
        return
    if choix < 1 or choix > len(resultats):
        print("Numero invalide.")
        return

    med_choisi = resultats[choix - 1]
    if deja_present(medicaments, med_choisi["marque"]):
        print("Ce medicament est deja dans votre collection.")
        return

    medicaments.append(med_choisi)
    donnees.sauvegarder(medicaments)
    print("Fiche ajoutee :", med_choisi["marque"])


def rechercher_local(medicaments):
    if len(medicaments) == 0:
        print("Votre collection est vide.")
        return

    mot = input("Mot-cle (marque, generique ou fabricant) : ").strip().lower()
    if mot == "":
        print("Saisie vide.")
        return

    trouves = []
    for med in medicaments:
        marque = med.get("marque", "").lower()
        generique = med.get("nom_generique", "").lower()
        fabricant = med.get("fabricant", "").lower()
        if mot in marque or mot in generique or mot in fabricant:
            trouves.append(med)

    if len(trouves) == 0:
        print("Aucune fiche ne correspond a votre recherche.")
    else:
        print(f"\n{len(trouves)} fiche(s) trouvee(s) :")
        for med in trouves:
            afficher_fiche(med)


def filtrer_par_voie(medicaments):
    if len(medicaments) == 0:
        print("Votre collection est vide.")
        return

    voie = input("Voie d'administration (ex: ORAL, TOPICAL) : ").strip().upper()
    if voie == "":
        print("Saisie vide.")
        return

    trouves = []
    for med in medicaments:
        if voie in med.get("voie", "").upper():
            trouves.append(med)

    if len(trouves) == 0:
        print(f"Aucun medicament trouve pour la voie {voie}.")
    else:
        print(f"\nMedicaments pour la voie {voie} :")
        for med in trouves:
            afficher_fiche(med)


def afficher_stats(medicaments):
    if len(medicaments) == 0:
        print("Aucune fiche pour calculer des statistiques.")
        return

    fabricants = set()
    par_voie = {}
    par_fabricant = {}

    for med in medicaments:
        fab = med.get("fabricant", "Inconnu")
        voie = med.get("voie", "Inconnue")

        fabricants.add(fab)
        par_voie[voie] = par_voie.get(voie, 0) + 1
        par_fabricant[fab] = par_fabricant.get(fab, 0) + 1

    print("\n--- Statistiques ---")
    print("Nombre total de fiches :", len(medicaments))
    print("Nombre de fabricants differents :", len(fabricants))

    print("Repartition par voie :")
    for voie, nb in par_voie.items():
        print(f"  - {voie} : {nb}")

    print("Repartition par fabricant :")
    for fab, nb in par_fabricant.items():
        print(f"  - {fab} : {nb}")


def supprimer_medicament(medicaments):
    if len(medicaments) == 0:
        print("Votre collection est vide.")
        return

    afficher_medicaments(medicaments)
    choix = lire_nombre("Numero de la fiche a supprimer (0 pour annuler) : ")
    if choix == 0:
        return
    if choix < 1 or choix > len(medicaments):
        print("Numero invalide.")
        return

    retire = medicaments.pop(choix - 1)
    donnees.sauvegarder(medicaments)
    print("Fiche supprimee :", retire["marque"])


def menu():
    medicaments = donnees.charger()
    print(f"Bienvenue ! {len(medicaments)} fiche(s) chargee(s) depuis {donnees.FICHIER}.")

    while True:
        print("\n=== Fiches Medicaments (openFDA) ===")
        print("1) Afficher les medicaments")
        print("2) Ajouter un medicament (via API)")
        print("3) Chercher par nom generique (via API)")
        print("4) Rechercher dans ma collection")
        print("5) Filtrer par voie d'administration")
        print("6) Statistiques")
        print("7) Supprimer une fiche")
        print("8) Exporter en CSV")
        print("9) Quitter")

        choix = input("Choix : ").strip()

        if choix == "1":
            afficher_medicaments(medicaments)
        elif choix == "2":
            ajouter_medicament(medicaments)
        elif choix == "3":
            ajouter_par_generique(medicaments)
        elif choix == "4":
            rechercher_local(medicaments)
        elif choix == "5":
            filtrer_par_voie(medicaments)
        elif choix == "6":
            afficher_stats(medicaments)
        elif choix == "7":
            supprimer_medicament(medicaments)
        elif choix == "8":
            donnees.exporter_csv(medicaments)
            print("Export termine dans", donnees.FICHIER_CSV)
        elif choix == "9":
            print("Au revoir !")
            break
        else:
            print("Choix invalide, veuillez entrer un chiffre entre 1 et 9.")


if __name__ == "__main__":
    menu()
