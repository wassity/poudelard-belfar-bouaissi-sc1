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

if __name__ == "__main__":
    introduction()
    creer_personnage()
