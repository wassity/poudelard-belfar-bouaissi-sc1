from poudelard.univers.maison import *

def rencontrer_amis(joueur) :
    printe('🚂 Vous montez à bord du Poudlard Express. Le train démarre lentement en direction du Nord...\nUn garçon roux entre dans votre compartiment, l’air amical\n— Salut ! Moi c’est Ron Weasley. Tu veux bien qu’on s’assoie ensemble ?\nQue répondez-vous ?\n1. Bien sûr, assieds-toi !\n2. Désolé, je préfère voyager seul.',1)
    a=input('Votre choix :').strip()
    if a=='1':
        joueur['Attributs']['loyauté']+=1
        printe('Ron sourit : — Génial ! Tu verras, Poudlard, c’est incroyable !',1)
    else :
        joueur['Attributs']['loyauté']+=1
        printe("Ron : — Je comprend, pas grave on est dans la cabine d'à coté si tu veux passer !", 1)

    printe('Une fille entre ensuite, portant déjà une pile de livres\n— Bonjour, je m’appelle Hermione Granger. Vous avez déjà lu ‘Histoire de la Magie’ ?\nQue répondez-vous ?\n1. Oui, j’adore apprendre de nouvelles choses !\n2. Euh… non, je préfère les aventures aux bouquins.',1)
    a = input('Votre choix :').strip()
    if a == '1':
        joueur['Attributs']['intelligence']+=1
        printe('— Hermione souriante : Enfin un jeune sorcier qui lis... Les autres ne connaissent même pas le bouquin de nom !', 1)
    else:
        joueur['Attributs']['courage']+=1
        printe("— Hermione fronce les sourcils : — Il faudrait pourtant s’y mettre un jour !", 1)


    printe('Puis un garçon blond entre avec un air arrogant.\n— Je suis Drago Malefoy. Mieux vaut bien choisir ses amis dès le départ, tu ne crois pas ?\nComment réagissez-vous ?\n1. Je lui serre la main poliment.\n2. Je l’ignore complètement.\n3. Je lui réponds avec arrogance.',1)
    a = input('Votre choix :').strip()
    if a == '1':
        joueur['Attributs']['ambition'] += 1
        printe('— Drago retorqua : Enchanté !',
            1)
    elif a == '2':
        joueur['Attributs']['loyauté'] += 1
        printe('— Drago : Drago fronce les sourcils, vexé. — Tu le regretteras !',
               1)
    else:
        joueur['Attributs']['courage'] += 1
        printe("— Drago : On se reverra...", 1)
    printe('Le train continue sa route. Le château de Poudlard se profile à l’horizon...\nTes choix semblent déjà en dire long sur ta personnalité !\nTes attributs mis à jour : ', 0)
    print(joueur['Attributs'])

def mot_de_bienvenue():
    printe("Le Professeur Dumbledore se lève de sa chaise en or pour prendre la parole :\nBienvenue ! Bienvenue pour une nouvelle année à Poudlard !\nAvant que nous commencions notre banquet, je voudrais dire\nquelques mots. Et les voici : Nigaud ! Grasdouble ! Bizarre ! Pincement !\nMerci ! ",1)
    input("Appuyez sur Entrée pour continuer...")


def ceremonie_repartition(joueur):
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

    printe("La cérémonie de répartition commence dans la Grande Salle...", 1)
    printe("Le Choixpeau magique t’observe longuement avant de poser ses questions :", 1)
    printe("", 1)
    maison_attribuee = repartition_maison(joueur, questions)
    printe("\nRésumé des scores :",1)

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

    for maison, points in scores_maisons.items():  # C'est ici que ça plantait
        print(f"{maison} : {points} points")

    joueur['Maison'] = maison_attribuee
    printe(f"Le Choixpeau s’exclame : {maison_attribuee} !!!", 1)
    printe(f"Tu rejoins les élèves de {maison_attribuee} sous les acclamations !", 1)


def installation_salle_commune(joueur):
    nom_maison = joueur["Maison"]
    donnees_maisons = load_fichier("data/maisons.json")#ne pas oublier de remetre bien pour le main
    if nom_maison in donnees_maisons:
        infos_maison = donnees_maisons[nom_maison]
        printe("Vous suivez les préfets à travers les couloirs du château...",1)
        input("Appuyez sur Entrée pour arriver devant l'entrée de la salle commune...")
        printe(infos_maison["description"],1)
        print(f"{infos_maison['message_installation']} ")
        print(f"🎨 Les couleurs de votre maison : {", ".join(infos_maison['couleurs'])}")


def lancer_chapitre_2(personnage):
    rencontrer_amis(personnage)
    print()
    mot_de_bienvenue()
    print()
    ceremonie_repartition(personnage)
    print()
    installation_salle_commune(personnage)
    print()
    printe("\n Résumé de la fin du Chapitre 2 ",1)
    afficher_personnage(personnage)
    print()
    printe("\nFin du Chapitre 2 ! L'aventure commence vraiment, les cours vous attendent...",1)
    input("Appuyez sur Entrée pour commencer le Chapitre 3...")

if __name__ == '__main__':

    joueur = {
        "Nom": 'babab',
        "Prenom": 'ferhat',
        "Argent": 100,
        "Inventaire": ['babab'],
        "Sortilèges": ['bliblablou'],
        "Attributs": {'courage':8,'intelligence':4,'loyauté':6,'ambition':5},
    }

    rencontrer_amis(joueur)
    afficher_personnage(joueur)