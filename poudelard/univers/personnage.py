from poudelard.utils.input_utils import *

def initialiser_personnage(nom, prenom, attributs) :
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
    printe("Profil du joueur : ",1)
    printe(f"Nom : {joueur['Nom']}",1)
    printe(f"Prenom : {joueur['Prenom']}",1)
    printe(f"Argent : {joueur['Argent']}",1)
    printe(f"Inventaire : {", ".join(joueur['Inventaire'])}",1)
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
    joueur['Argent'] = joueur['Argent'] + montant
    return joueur

def ajouter_objet(joueur, cle, objet):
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
    initialiser_personnage('malik', 'bouaissi', joueur["Attributs"])
    afficher_personnage(joueur)
    print(modifier_argent(joueur, -2))
    print(ajouter_objet(joueur, 'Inventaire','hiuihjh'))
