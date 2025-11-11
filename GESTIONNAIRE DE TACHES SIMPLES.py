username=input("Entrer un nom de l'utilisateur : ")
print("username : ",username)
tasks = []

while True:
    print("\n=== MENU ===")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Supprimer une tâche")
    print("4. Quitter")

    choix = input("Choisis une option (1-4) : ")

    if choix == "1":
        tache = input("Entre ta tâche : ")
        tasks.append(tache)
        print("✅ Tâche ajoutée !")

    elif choix == "2":
        if not tasks:
            print("Aucune tâche enregistrée.")
        else:
            print("\n--- Tes tâches ---")
            for i, t in enumerate(tasks, 1):
                print(f"{i}. {t}")

    elif choix == "3":
        num = int(input("Numéro de la tâche à supprimer : "))
        if 1 <= num <= len(tasks):
            tasks.pop(num - 1)
            print("🗑 Tâche supprimée.")
        else:
            print("Numéro invalide.")

    elif choix == "4":
        print(" Au revoir username !")
        break
    else:
        print("Choix invalide,username, essaie encore.")