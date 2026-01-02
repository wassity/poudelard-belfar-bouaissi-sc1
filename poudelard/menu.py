from chapitres.chapitre_1 import *
from chapitres.chapitre_2 import *
from chapitres.chapitre_3 import *
from chapitres.chapitre_4 import *
from utils.input_utils import *


def afficher_menu_principal():
    printe('1. Lancer le Chapitre 1 – L’arrivée dans le monde magique.',1)
    printe("2. Quitter le jeu.",1)

def lancer_choix_menu():
    maisons = {
        "Gryffondor": 0,
        "Serpentard": 0,
        "Poufsouffle": 0,
        "Serdaigle": 0
    }

    while True:
        afficher_menu_principal()
        choix = input("> ").strip()
        if choix == '1':
            joueur = lancer_chapitre_1()
            print()
            lancer_chapitre_2(joueur)
            print()
            lancer_chapitre_3(joueur, maisons)
            print()
            lancer_chapitre4_quidditch(joueur, maisons)
        elif choix == '2':
            printe("Au revoir, jeune sorcier !",1)
            exit()
        else:
            printe("Choix invalide.", 1)





