from poudelard.utils.input_utils import *
from poudelard.univers.personnage import *
from poudelard.univers.maison import *
import random

def apprendre_sorts(joueur, chemin_fichier = "../data/sorts.json"):
    printe("Tu commences tes cours de magie à Poudlard...", 1)
    sorts = load_fichier(chemin_fichier)

    compteur_sorts = 0
    utilitaire = 0
    offensif = 0
    defensif = 0

    while compteur_sorts < 5:
        sort = random.choice(sorts)
        if sort["type"] == "Utilitaire" and utilitaire < 3 and sort not in joueur["Sortilèges"]:
            joueur["Sortilèges"].append(sort)
            printe(f"Tu viens d'apprendre le sortilège : {sort["nom"]} ({sort["type"]})", 1)
            compteur_sorts += 1
            utilitaire += 1
            input("Appuyez sur Entrée pour continuer...")
        elif sort["type"] == "Offensif" and offensif < 1 and sort not in joueur["Sortilèges"]:
            joueur["Sortilèges"].append(sort)
            printe(f"Tu viens d'apprendre le sortilège : {sort["nom"]} ({sort["type"]})", 1)
            compteur_sorts += 1
            offensif += 1
            input("Appuyez sur Entrée pour continuer...")
        elif sort["type"] == "Défensif" and defensif < 1 and sort not in joueur["Sortilèges"]:
            joueur["Sortilèges"].append(sort)
            printe(f"Tu viens d'apprendre le sortilège : {sort["nom"]} ({sort["type"]})", 1)
            compteur_sorts += 1
            defensif += 1
            input("Appuyez sur Entrée pour continuer...")

    printe("\nTu as terminé ton apprentissage de base à Poudlard !", 1)
    printe("Voici les sortilèges que tu maîtrises désormais :\n", 1)

    for sort in joueur["Sortilèges"]:
        printe(f"- {sort["nom"]} ({sort["type"]}) : {sort["description"]}",1)

def quiz_magie(joueur, chemin_fichier="../data/quiz_magie.json"):
    printe("Bienvenue au quiz de magie de Poudlard !",1)
    printe("Réponds correctement aux 4 questions pour faire gagner des points à ta maison.\n", 1)

    questions = load_fichier(chemin_fichier)
    questions_tirees = []
    compteur_questions = 0
    score = 0

    while compteur_questions < 4:
        question = random.choice(questions)
        if question not in questions_tirees:
            compteur_questions += 1
            printe(f"{compteur_questions}. {question["question"]}",1)
            reponse = input("> ")
            if reponse == question["reponse"]:
                printe("Bonne réponse ! +25 points pour ta maison.", 1)
                score += 25
            else:
                printe(f"Mauvaise réponse. La bonne réponse était : {question["reponse"]}",1)

    printe(f"Score obtenu : {score} points", 1)

    return score

def lancer_chapitre_3(personnage, maisons):
    apprendre_sorts(personnage)
    print()
    score = quiz_magie(joueur)
    actualiser_points_maison(maisons, joueur["Maison"], score)
    print()
    printe(f"La maison actuellement en tête est : {afficher_maison_gagnante(maisons)}", 1)
    print()
    afficher_personnage(personnage)


if __name__ == '__main__':
    joueur = {
        "Nom": 'babab',
        "Prenom": 'ferhat',
        "Argent": 100,
        "Inventaire": ['babab'],
        "Sortilèges": [],
        "Attributs": {'courage': 8, 'intelligence': 4, 'loyauté': 6, 'ambition': 5},
        "Maison" : "Serpentard",
    }

    maisons = {
        "Gryffondor": 0,
        "Serpentard": 0,
        "Poufsouffle": 0,
        "Serdaigle": 0
    }

    #apprendre_sorts(joueur)
    #quiz_magie(joueur)
    lancer_chapitre_3(joueur, maisons)
