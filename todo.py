from stockage import charger_taches, sauvegarder_taches

def afficher_taches(taches: list[dict]) -> None:
    if not taches:
        print("\nAucune taches a afficher.")
        return
    print("\n---liste de taches---")
    for index, tache in enumerate(taches, start=1):
        status= "V" if tache["terminer"] else " "
        print (f"{index}. [{status}] {tache['titre']}")

def ajouter_taches(taches: list[dict], titre: str) -> None:
    titre_propre = titre.strip()
    if not titre_propre:
        print("\nle titre est mal formatter ou est vide")
        return
    print("\n---titre ajouter---")
    taches.append({"titre": titre_propre, "terminer": False})
    sauvegarder_taches(taches)
    print(f"Tache ajouter : {titre_propre}")

def terminer_tache(taches: list[dict], numero: int) -> None:
    if 1 <= numero <= len(taches):
        tache = taches[numero - 1]
        tache["terminee"] = not tache["terminee"]
        sauvegarder_taches(taches)
        etat = "terminee" if tache["terminee"] else "en cours"
        print(f"Tache #{numero} marquee comme {etat}.")
    else:
        print("Numero de tache invalide.")

def supprimer_taches(taches: list[dict], numero: int) -> None:
    if 1 <= numero <= len(taches):
        supprimer = taches.pop(numero - 1)
        sauvegarder_taches(taches)
        print(f"Tache supprimer : {supprimer["titre"]}")
    else:
        print("Numero de taches invalide.")

def demander_numero(message: str) -> int | None:
    valeur = input(message).strip()
    if not valeur.isdigit():
        print("Veuillez entrer un numéro valide.")
        return None
    return int(valeur)

def main() -> None:
    taches = charger_taches()

    while True:
        print("\n=== Gestionnaire de tâches ===")
        print("1. Afficher les tâches")
        print("2. Ajouter une tâche")
        print("3. Terminer / Réactiver une tâche")
        print("4. Supprimer une tâche")
        print("5. Quitter")

    while True:
        if choix == "1":
            afficher_taches(taches)
        elif choix == "2":
            titre = input("Titre de la nouvelle tâche : ")
            ajouter_tache(taches, titre)
        elif choix == "3":
            afficher_taches(taches)
            num = demander_numero("Numéro de la tâche à modifier : ")
            if num is not None:
                basculer_tache(taches, num)
        elif choix == "4":
            afficher_taches(taches)
            num = demander_numero("Numéro de la tâche à supprimer : ")
            if num is not None:
                supprimer_tache(taches, num)
        elif choix == "5":
            print("À bientôt !")
            break
        else:
            print("Choix non reconnu.")
    
    choix = input("Votre choix: ").strip()

    if __name__== "__main-__" :
        main()