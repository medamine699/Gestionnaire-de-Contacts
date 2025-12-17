contact = []

def ajouter_contact(nom, tel, email) :
    contact.append({"Nom" : nom, "Téléphone" : tel, "Email" : email})

def afficher_contacts() :
    for i in contact :
        print(f"{i['Nom']} - {i['Téléphone']} - {i['Email']}")

def rechercher_contact(nom) :
    for i in contact :
        if i['Nom'].lower() == nom.lower() :
            print(f"Trouvé : {i['Nom']} - {i['Téléphone']} - {i['Email']}")
            return
    print("Contact introuvable.")

def suprimer_contact(nom) :
    for i in contact :
        if i['Nom'].lower() == nom.lower() :
            contact.remove(i)
            print(f"Contact supprimé.")
            return
    print("Contact introuvable.")


