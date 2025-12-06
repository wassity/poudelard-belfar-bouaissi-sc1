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

if __name__ == '__main__':
    print()
    maisons = {
        "Gryffondor": 0,
        "Serpentard": 0,
        "Poufsouffle": 0,
        "Serdaigle": 0
    }


    """
    print(actualiser_points_maison(maisons, "Serdaigle", 8))
    print(actualiser_points_maison(maisons, "Poufsouffle", -3))
    """

    """
    print(afficher_maison_gagnante(maisons))
    """
