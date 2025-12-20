from poudelard.utils.input_utils import *
from poudelard.univers.personnage import *
import random

def actualiser_points_maison(maisons, nom_maison, points):
    maisons[nom_maison] += points
    return maisons

def afficher_maison_gagnante(maisons):
    max_points = None
    gagnantes = []

    for maison in maisons:
        if max_points is None:
            max_points = maisons[maison]
        elif maisons[maison] > max_points:
            max_points = maisons[maison]

    for maison in maisons:
        if max_points is None:
            return None
        elif maisons[maison] >=  max_points:
            gagnantes.append(maison)

    return gagnantes

def repartition_maison(joueur, questions):
    scores_maisons = {
        "Gryffondor": 0,
        "Serpentard": 0,
        "Poufsouffle": 0,
        "Serdaigle": 0
    }

    for attribut in joueur["Attributs"]:
        if attribut == "courage":
            scores_maisons["Gryffondor"] = joueur["Attributs"][attribut] * 2
        elif attribut == "intelligence":
            scores_maisons["Serdaigle"] = joueur["Attributs"][attribut] * 2
        elif attribut == "loyauté":
            scores_maisons["Poufsouffle"] = joueur["Attributs"][attribut] * 2
        elif attribut == "ambition":
            scores_maisons["Serpentard"] = joueur["Attributs"][attribut] * 2

    for question in questions:
        reponse = demander_choix(question[0], question[1])
        for i in range(len(question)):
            if reponse == question[1][i]:
                maison = question[2][i]
                scores_maisons[maison] += 3
        print()

    maison_du_joueur = random.choice(afficher_maison_gagnante(scores_maisons))
    return maison_du_joueur


if __name__ == '__main__':
    print()
    maisons = {
        "Gryffondor": 0,
        "Serpentard": 0,
        "Poufsouffle": 0,
        "Serdaigle": 0
    }

    joueur = initialiser_personnage("Ziggy", "Diggy", {"courage" : 8, "intelligence" : 8, "loyauté" : 8, "ambition" : 8, })

    questions = [
        (
            "Tu vois un ami en danger. Que fais-tu ?",
            ["Je fonce l'aider", "Je réfléchis à un plan", "Je cherche de l’aide", "Je reste calme et j’observe"],
            ["Gryffondor", "Serpentard", "Poufsouffle", "Serdaigle"]
        ),
        (
            "Quel trait te décrit le mieux ?",
            ["Courageux et loyal", "Rusé et ambitieux", "Patient et travailleur", "Intelligent et curieux"],
            ["Gryffondor", "Serpentard", "Poufsouffle", "Serdaigle"]
        ),
        (
            "Face à un défi difficile, tu...",
            ["Fonces sans hésiter", "Cherches la meilleure stratégie", "Comptes sur tes amis", "Analyses le problème"],
            ["Gryffondor", "Serpentard", "Poufsouffle", "Serdaigle"]
        )
    ]

    """
    print(actualiser_points_maison(maisons, "Serdaigle", 8))
    print(actualiser_points_maison(maisons, "Poufsouffle", -3))
    """

    """
    print(afficher_maison_gagnante(maisons))
    """

    """
    print(repartition_maison(joueur, questions))
    """