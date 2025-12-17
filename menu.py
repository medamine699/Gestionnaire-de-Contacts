from fonction import *

while True :
    print("\n--- Menu ---")
    print("1. Ajouter un contact")
    print("2. Afficher les contacts")
    print("3. Rechercher un contact")
    print("4. Suprimer un contact")
    print("5. Quitter")

    choix = int(input("Choisis une option : "))

    if choix == 1 :
        nom = input("Nom : ")
        tel = input("Téléphone : ")
        email = input("Email : ")
        ajouter_contact(nom, tel, email)

    elif choix == 2 :
        afficher_contacts()

    elif choix == 3 :
        nom = input("Nom à rechercher : ")
        rechercher_contact(nom)

    elif choix == 4 :
        nom = input("Nom à supprimer : ")
        suprimer_contact(nom)

    elif choix == 5 :
        print("Vous avez quitter!")
        break

    else:
        print("Option invalide.")


