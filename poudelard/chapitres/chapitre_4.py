from poudelard.univers.maison import *
from poudelard.univers.personnage import *
from poudelard.utils.input_utils import *
import random

def creer_equipe(maison, equipe_data, est_joueur=False, joueur=None):
    equipe = {
        'nom' : maison,
        'score' : 0,
        'a_marque' : 0,
        'a_stoppe': 0,
        'attrape_vifdor': False,
        'joueurs': equipe_data
    }

    if est_joueur == True and joueur is not None:
        nouveaux_joueurs = [f"{joueur['Prenom']} {joueur['Nom']} (Attrapeur)"]
        for membre in equipe_data:
            if "Attrapeur" not in membre or "Attrapeuse" not in membre:
                nouveaux_joueurs.append(membre)
        equipe["joueurs"] = nouveaux_joueurs

    return equipe

if __name__ == '__main__':
    joueur = {
        "Nom": 'babab',
        "Prenom": 'ferhat',
        "Argent": 100,
        "Inventaire": ['babab'],
        "Sortilèges": ['bliblablou'],
        "Attributs": {'courage': 8, 'intelligence': 4, 'loyauté': 6, 'ambition': 5},
    }

    equipes = load_fichier("../data/equipes_quidditch.json")
    equipe_data = equipes["Gryffondor"]["joueurs"]

    equipe1 = creer_equipe("Gryffondor", equipe_data)
    equipe2 = creer_equipe("Gryffondor", equipe_data, True)
    equipe3 = creer_equipe("Gryffondor", equipe_data, joueur = joueur)
    equipe4 = creer_equipe("Gryffondor", equipe_data, True, joueur)

    print(equipe1)
    print(equipe2)
    print(equipe3)
    print(equipe4)



