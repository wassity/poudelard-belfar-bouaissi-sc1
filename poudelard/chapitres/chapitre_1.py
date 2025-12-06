from poudelard.utils.input_utils import *
from poudelard.univers.personnage import *

def introduction():
    printe("---------------------------------------------------------",1)
    printe("Bienvenue, jeune sorcier(e), dans le monde de la magie !",1)
    printe("Votre aventure commence aujourd'hui. Préparez-vous à découvrir",1)
    printe("des secrets oubliés et à forger votre propre destinée.",1)
    printe("---------------------------------------------------------",1)
    input("\nAppuyez sur Entrée pour commencer l'aventure...")

def creer_personnage():
    printe("Entrez le nom de votre personnage : ", 0)
    nom = input()

    printe("Entrez le prénom de votre personnage : ", 0)
    prenom = input()

    print()
    attributs = {}
    printe("Choisissez vos attributs :", 1)
    attributs["courage"] = demander_nombre("Niveau de courage (1-10) : ", 1, 10)
    attributs["intelligence"] = demander_nombre("Niveau d’intelligence (1-10) : ", 1, 10)
    attributs["loyauté"] = demander_nombre("Niveau de loyauté (1-10) : ", 1, 10)
    attributs["ambition"] = demander_nombre("Niveau d’ambition (1-10) : ", 1, 10)

    joueur = initialiser_personnage(nom, prenom, attributs)
    afficher_personnage(joueur)

    return joueur

def recevoir_lettre():
    printe("Une chouette traverse la fenêtre et vous apporte une lettre scellée du sceau de Poudlard...", 1)
    printe("« Cher élève,\nNous avons le plaisir de vous informer que vous avez été admis à l’école de sorcellerie de Poudlard ! »", 1)
    choix = demander_choix("Souhaitez-vous accepter cette invitation et partir pour Poudlard ?",
                           ["Oui, bien sûr !", "Non, je préfère rester avec l’oncle Vernon..."])

    if choix == "Non, je préfère rester avec l’oncle Vernon...":
        print()
        printe("Vous déchirez la lettre, l’oncle Vernon pousse un cri de joie:", 1)
        printe("« EXCELLENT ! Enfin quelqu’un de NORMAL dans cette maison ! »", 1)
        printe("Vous rejoignez l'EFREI à la place, le monde magique ne saura jamais que vous existiez... Fin du jeu.", 1)
        exit()

def rencontrer_hagrid(personnage):
    printe(f"Hagrid : 'Salut {personnage["Prenom"]} ! Je suis venu t’aider à faire tes achats sur le Chemin de Traverse.'", 1)
    choix = demander_choix("Voulez-vous suivre Hagrid ?",
                           ["Oui", "Non"])
    if choix == "Oui":
        printe("Vous suivez Hagrid.", 1)
    elif choix == "Non":
        printe("Hagrid insiste gentiment et vous entraîne quand même avec lui!", 1)

def acheter_fournitures(personnage):
    GRAS = '\033[1m'
    RESET = '\033[0m'
    inventaire = load_fichier("../data/inventaire.json")

    printe(f"{GRAS}Bienvenue sur le Chemin de Traverse !{RESET}", 1)
    print()
    printe("Catalogue des objets disponibles :", 1)

    for objet in inventaire:
        printe(f"{objet}. {inventaire[objet][0]} - {inventaire[objet][1]} galions", 1)

    objets_obligatoires = [inventaire["1"], inventaire["2"], inventaire["4"]]
    somme_objets_obligatoires = 0
    for objet in objets_obligatoires:
        somme_objets_obligatoires += objet[1]

    while personnage["Argent"] >= somme_objets_obligatoires and len(objets_obligatoires) > 0:
        print()
        print()

        printe(f"Vous avez {personnage["Argent"]} galions", 1)
        printe(f"{GRAS}Objets obligatoires restants à acheter : {RESET}", 0)
        for i in range(len(objets_obligatoires)):
            if i == len(objets_obligatoires) - 1:
                printe(f"{GRAS}{objets_obligatoires[i][0]}{RESET}", 1)
            else:
                printe(f"{GRAS}{objets_obligatoires[i][0]}, {RESET}", 0)

        nombre_objet_achete = demander_nombre("Entrez le numéro de l'objet à acheter : ", 1, 8)
        while inventaire[str(nombre_objet_achete)][1] > personnage["Argent"]:
            printe("Trop cher !", 1)
            nombre_objet_achete = demander_nombre("Entrez le numéro de l'objet à acheter : ", 1, 8)

        objet_achete = inventaire[str(nombre_objet_achete)]
        printe(f"Vous avez acheté : {objet_achete[0]} (-{objet_achete[1]} galions).", 1)

        modifier_argent(personnage, -objet_achete[1])
        ajouter_objet(personnage, "Inventaire", objet_achete[0])

        if objet_achete in objets_obligatoires:
            objets_obligatoires.remove(objet_achete)

        somme_objets_obligatoires = 0
        for objet in objets_obligatoires:
            somme_objets_obligatoires += objet[1]

    print()
    print()

    if len(objets_obligatoires) > 0:
        printe(f"Vous avez {personnage["Argent"]} galions", 1)
        printe("Vous n'avez plus d'argent et vous n'avez pas séléctionné tous les objets obligatoires. Perdu !", 1)
        exit()
    elif personnage["Argent"] < 5:
        printe(f"Vous avez {personnage["Argent"]} galions", 1)
        printe("Vous n'avez plus assez d'argent pour acheter quoi que ce soit. Perdu !", 1)
        exit()
    else:
        printe(f"{GRAS}Tous les objets obligatoires ont été achetés !{RESET}", 1)

    print()
    print()

    animaux = {
        "1" : ["Chouette", 20],
        "2": ["Chat", 15],
        "3": ["Rat", 10],
        "4": ["Crapaud", 5]
    }

    printe(f"{GRAS}Il est temps de choisir votre animal de compagnie pour Poudlard !{RESET}", 1)
    printe(f"Vous avez {personnage["Argent"]} galions", 1)
    printe(f"Voici les animaux disponibles :", 1)

    for animal in animaux:
        printe(f"{animal}. {animaux[animal][0]} - {animaux[animal][1]} galions", 1)
    printe("Quel animal voulez-vous ?", 1)

    nombre_choix_animal = demander_nombre("Votre choix : ", 1, 4)
    while animaux[str(nombre_choix_animal)][1] > personnage["Argent"]:
        printe("Trop cher !", 1)
        nombre_choix_animal = demander_nombre("Votre choix : ", 1, 4)

    choix_animal = animaux[str(nombre_choix_animal)]
    printe(f"Vous avez acheté : {choix_animal[0]} (-{choix_animal[1]} galions).", 1)

    modifier_argent(personnage, -choix_animal[1])
    ajouter_objet(personnage, "Inventaire", choix_animal[0])

    printe(f"Tous les objets obligatoires ont été achetés avec succès ! {GRAS}Voici votre inventaire final :{RESET}", 1)
    afficher_personnage(personnage)

def lancer_chapitre_1():
    introduction()
    personnage = creer_personnage()
    print()
    recevoir_lettre()
    print()
    rencontrer_hagrid(personnage)
    print()
    acheter_fournitures(personnage)

    GRAS = '\033[1m'
    RESET = '\033[0m'
    printe(f"\n{GRAS}Fin du Chapitre 1 ! Votre aventure commence à Poudlard...{RESET}", 1)

    return personnage



if __name__ == "__main__":
    print("", end="") #NE PAS LE METTRE EN COMMENTAIRE
    # introduction()
    # joueur = creer_personnage()
    # recevoir_lettre()
    """
    joueur = {
        "Nom": "Blabla",
        "Prenom": "Glagla",
        "Argent": 100,
        "Inventaire": [],
        "Sortilèges": [],
        "Attributs": {"courage": 2, "intelligence": 5, "loyauté": 2, "ambition": 2}
    }
    """
    # rencontrer_hagrid(joueur)
    # acheter_fournitures(joueur)
    lancer_chapitre_1()
