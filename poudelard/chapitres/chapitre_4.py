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
            print(f"🥅 {equipe_attaque["joueurs"][0]} marque un but pour {equipe_attaque["nom"]} ! (+10 points)")
        else:
            index_joueur = random.randint(1, 6)
            print(f"🥅 {equipe_attaque["joueurs"][index_joueur]} marque un but pour {equipe_attaque["nom"]} ! (+10 points)")

    else:
        equipe_defense['a_stoppe'] += 1
        print(f"❌ {equipe_defense["nom"]} bloque l’attaque !")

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
    data_equipes = load_fichier("data/equipes_quidditch.json")

    maison_joueur = joueur.get("Maison")
    maisons_possibles = []
    for maison in maisons:
        maisons_possibles.append(maison)

    if maison_joueur in maisons_possibles:
        maisons_possibles.remove(maison_joueur)
    maison_adverse = random.choice(maisons_possibles)

    printe(f"\n⚔️ Match de Quidditch : {maison_joueur} vs {maison_adverse} !", 1)

    equipe_joueur = creer_equipe(maison_joueur, data_equipes[maison_joueur]['joueurs'], est_joueur=True, joueur=joueur)
    equipe_adverse = creer_equipe(maison_adverse, data_equipes[maison_adverse]['joueurs'], est_joueur=False)

    afficher_equipe(maison_joueur, equipe_joueur)
    afficher_equipe(maison_adverse, equipe_adverse)

    printe(f"\nTu joues pour {maison_joueur} en tant qu'Attrapeur !", 1)
    input("\nAppuyez sur Entrée pour lancer le match...")

    match = True
    for i in range(20):
        if match == False:
            break

        print(f"\n--- TOUR {i + 1} ---")
        tentative_marque(equipe_joueur, equipe_adverse, joueur_est_joueur=True)
        tentative_marque(equipe_adverse, equipe_joueur, joueur_est_joueur=False)
        afficher_score(equipe_joueur, equipe_adverse)

        if apparition_vifdor():
            printe("///////// LE VIF D'OR APPARAÎT ! //////////", 1)
            equipe_vifdor = attraper_vifdor(equipe_joueur, equipe_adverse)
            printe(f"L'équipe qui l'attrappe est {equipe_vifdor["nom"]}",1)
            match = False

        if match:
            input("Appuyez sur Entrée pour passer au tour suivant...")

    printe("FIN DU MATCH", 1)
    afficher_score(equipe_joueur, equipe_adverse)

    if equipe_joueur['score'] > equipe_adverse['score']:
        vainqueur = equipe_joueur['nom']
        printe(f"👍 VICTOIRE ! {maison_joueur} remporte le match !", 1)
    elif equipe_adverse['score'] > equipe_joueur['score']:
        vainqueur = equipe_adverse['nom']
        printe(f"👎 DÉFAITE... {maison_adverse} remporte le match.", 1)
    else:
        printe("🟰 MATCH NUL ! Une égalité parfaite.", 1)
    printe(f"\n+500 points pour {vainqueur} !", 1)
    actualiser_points_maison(maisons, vainqueur, 500)

    input("\nAppuyez sur Entrée pour terminer le match...")

def lancer_chapitre4_quidditch(joueur, maisons):
    match_quidditch(joueur, maisons)
    print()
    printe("Fin du Chapitre 4 ! Quelle performance incroyable sur le terrain !",1)
    printe("\nRÉSULTATS DE LA COUPE DES QUATRE MAISONS",1)
    printe("VAINQUEUR : ",0 )
    printe(afficher_maison_gagnante(maisons),1)
    print()
    printe("\nÉtat final de votre sorcier ",1)
    afficher_personnage(joueur)
    print()
    printe("Bravo vous êtes arrivés à la fin du jeu, appuyez sur Entrée pour revenir au Menu Principal", 1)
    input()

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

    maisons = {
        "Algérie": 0,
        "Gryffondor": 0,
        "Serpentard": 0,
        "Poufsouffle": 0,
        "Serdaigle": 0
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

    match_quidditch(joueur, maisons)



