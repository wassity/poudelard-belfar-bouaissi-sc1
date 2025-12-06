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
    print()
    if choix == "Non, je préfère rester avec l’oncle Vernon...":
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

if __name__ == "__main__":
    print("", end="") #NE PAS LE METTRE EN COMMENTAIRE
    # introduction()
    # joueur = creer_personnage()
    # recevoir_lettre()
    # rencontrer_hagrid(joueur)
