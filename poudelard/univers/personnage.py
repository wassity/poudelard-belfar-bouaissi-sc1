def initialiser_personnage(nom, prenom, attributs) :
    '''Cette fonction crée un dictionnaire pour représenter le personnage du joueur
    La fonction retourne ensuite ce dictionnaire complet, qui servira de base pour toutes les
    interactions avec le personnage dans le jeu.'''
    personnage = {
        "Nom": nom,
        "Prenom": prenom,
        "Argent": 100,
        "Inventaire": [],
        "Sortilèges": [],
        "Attributs": attributs,
                  }
    return personnage
if __name__ == '__main__':
    print(initialiser_personnage('bababa','ffff',{"memem":"dmdm"}))