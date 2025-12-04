from poudelard.utils.input_utils import *

def initialiser_personnage(nom, prenom, attributs) :
    '''Cette fonction crée un dictionnaire pour représenter le personnage du joueur
    La fonction retourne ensuite ce dictionnaire complet, qui servira de base pour toutes les
    interactions avec le personnage dans le jeu.'''
    joueur = {
        "Nom": nom,
        "Prenom": prenom,
        "Argent": 100,
        "Inventaire": [],
        "Sortilèges": [],
        "Attributs": attributs,
                  }
    return joueur

def afficher_personnage(joueur):
    '''Cette fonction permet d’aVicher les informations du personnage du joueur : nom complet,
montant d’argent disponible, attributs, contenu de l’inventaire et sortilèges maîtrisés, ainsi que
toutes les nouvelles informations qui pourraient être ajoutées au personnage au fil du jeu'''

    printe("Profil du joueur : ",1)
    printe(f"Nom : {joueur['Nom']}",1)
    printe(f"Prenom : {joueur['Prenom']}",1)
    printe(f"Argent : {joueur['Argent']}",1)
    printe(f"Inventaire : {joueur['Inventaire']}",1)
    printe(f"Sortilèges : {joueur['Sortilèges']}",1)
    printe("Attributs :",1)
    printe(' - courage : ',0)
    print(joueur['Attributs']['courage'])
    printe( ' - intelligence : ',0)
    print(joueur['Attributs']['intelligence'])
    printe( ' - loyauté : ',0)
    print(joueur['Attributs']['loyauté'])
    printe( ' - ambition : ',0)
    print(joueur['Attributs']['ambition'])

def modifier_argent(joueur, montant):
    '''Cette fonction reçoit un entier positif ou négatif (le paramètre montant) et l’ajoute au montant
    d’argent actuel du personnage du joueur'''
    joueur['Argent'] = joueur['Argent'] + montant
    return joueur

def ajouter_objet(joueur, cle, objet):
    '''Cette fonction ajoute un objet à la liste correspondant au champ indiqué par le paramètre cle
    dans le dictionnaire joueur. Le paramètre cle peut être "Inventaire" ou "Sortilèges". L’objet est
    passé sous forme de chaîne de caractères et est ajouté à la liste spécifiée. '''
    joueur[cle].append(objet)

    return joueur

if __name__ == '__main__':

    joueur = {
        "Nom": 'babab',
        "Prenom": 'ferhat',
        "Argent": 100,
        "Inventaire": ['babab'],
        "Sortilèges": ['bliblablou'],
        "Attributs": {'courage':8,'intelligence':4,'loyauté':6,'ambition':5},
    }
    '''
    afficher_personnage(joueur)
    '''
    '''
    print(modifier_argent(joueur, -2))
    '''
    '''
    print(ajouter_objet(joueur, 'Inventaire','hiuihjh'))
    '''