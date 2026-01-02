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

def tentative_marque(equipe_attaque, equipe_defense, joueur_est_joueur=False):
    proba_but = random.randint(1, 10)

    if proba_but >= 6:
        equipe_attaque['score'] += 10
        equipe_attaque['a_marque'] += 1

        if joueur_est_joueur == True:
            print(f"{equipe_attaque["joueurs"][0]} marque un but pour {equipe_attaque["nom"]} ! (+10 points)")
        else:
            index_joueur = random.randint(1, 6)
            print(f"{equipe_attaque["joueurs"][index_joueur]} marque un but pour {equipe_attaque["nom"]} ! (+10 points)")

    else:
        equipe_defense['a_stoppe'] += 1
        print(f"{equipe_defense["nom"]} bloque l’attaque !")

def apparition_vifdor():
    proba_vifdor = random.randint(1, 6)

    if proba_vifdor == 6:
        return True
    else:
        return False

def attraper_vifdor(e1, e2):
    equipe_gagnante = random.choice([e1, e2])

    if equipe_gagnante == e1:
        e1['score'] += 150
        e1['attrape_vifdor'] = True
        return e1

    elif equipe_gagnante == e2:
        e2['score'] += 150
        e2['attrape_vifdor'] = True
        return e2

def afficher_score(e1, e2):
    printe("Score actuel :\n", 1)
    printe(f"💙 {e1["nom"]} : {e1["score"]} points", 1)
    printe(f"️❤️ {e2["nom"]} : {e2["score"]} points", 1)

def afficher_equipe(maison, equipe):
    printe(f"Equipe de {maison} :\n", 1)
    for i in range(len(equipe["joueurs"])):
         printe(f" - {equipe['joueurs'][i]}\n",1)

def  match_quidditch(joueur, maisons):
    equipes = load_fichier("../data/equipes_quidditch.json")

    maison_joueur = joueur["Maison"]

    liste_maisons = []
    for maison in equipes:
        if maison != maison_joueur:
            liste_maisons.append(maison)

    maison_adverse = random.choice(liste_maisons)

    equipe_joueur







def lancer_chapitre4_quidditch(joueur, maisons):
    match_quidditch(joueur, maisons)
    printe("Fin du Chapitre 4 ! Quelle performance incroyable sur le terrain !",1)
    printe(" RÉSULTATS DE LA COUPE DES QUATRE MAISONS",1)
    afficher_maison_gagnante(maisons)
    printe("\n État final de votre sorcier ",1)
    afficher_personnage(joueur)


if __name__ == '__main__':
    joueur = {
        "Nom": 'babab',
        "Prenom": 'ferhat',
        "Argent": 100,
        "Inventaire": ['babab'],
        "Sortilèges": ['bliblablou'],
        "Attributs": {'courage': 8, 'intelligence': 4, 'loyauté': 6, 'ambition': 5},
        "Maison": "Gryffondor"
    }

    equipes = load_fichier("../data/equipes_quidditch.json")
    equipe_data = equipes["Gryffondor"]["joueurs"]
    equipe_data2 = equipes["Poufsouffle"]["joueurs"]

    equipe1 = creer_equipe("Gryffondor", equipe_data)
    equipe2 = creer_equipe("Gryffondor", equipe_data, True)
    equipe3 = creer_equipe("Gryffondor", equipe_data, joueur = joueur)
    equipe4 = creer_equipe("Gryffondor", equipe_data, True, joueur)

    # afficher_equipe('Gryffondor', equipe1)
    """
    tentative_marque(equipe4, equipe1)
    print(equipe4)
    print(equipe1)

    print(apparition_vifdor())

    print(attraper_vifdor(equipe4, equipe1))

    afficher_score(equipe4, equipe1)
    afficher_equipe('Gryffondor',equipe1)
    print(joueur)
    """

    match_quidditch(joueur, None)



