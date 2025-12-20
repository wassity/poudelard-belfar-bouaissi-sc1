from poudelard.utils.input_utils import *
from poudelard.univers.personnage import *
from poudelard.chapitres.chapitre_1 import *

def rencontrer_amis(joueur) :
    printe('Vous montez à bord du Poudlard Express. Le train démarre lentement en direction du Nord...\nUn garçon roux entre dans votre compartiment, l’air amical\n— Salut ! Moi c’est Ron Weasley. Tu veux bien qu’on s’assoie ensemble ?\nQue répondez-vous ?\n1. Bien sûr, assieds-toi !\n2. Désolé, je préfère voyager seul.',1)
    a=input('Votre choix :')
    if a==1:
        joueur['Attributs']['loyauté']+=1
        printe('Ron sourit : — Génial ! Tu verras, Poudlard, c’est incroyable !',1)
    else :
        joueur['Attributs']['loyauté']+=1
        printe("Ron  : — Je comprend, pas grave on est dans la cabine d'à coté si tu veux passer !", 1)

    printe('Une fille entre ensuite, portant déjà une pile de livres\n— Bonjour, je m’appelle Hermione Granger. Vous avez déjà lu ‘Histoire de la Magie’ ?\nQue répondez-vous ?\n1. Oui, j’adore apprendre de nouvelles choses !\n2. Euh… non, je préfère les aventures aux bouquins.',1)

    a = input('Votre choix :')
    if a == 1:
        joueur['Attributs']['loyauté']+=1
        printe('Hermione souriante : Enfin un jeune sorcier qui lis... Les autres ne connaissent même pas le bouquin de nom !', 1)
    else:
        joueur['Attributs']['loyauté']+=1
        printe("Hermione fronce les sourcils : — Il faudrait pourtant s’y mettre un jour !", 1)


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