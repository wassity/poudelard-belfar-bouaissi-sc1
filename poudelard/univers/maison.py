def actualiser_points_maison(maisons, nom_maison, points):
    maisons[nom_maison] += points
    return maisons


if __name__ == '__main__':
    print()
    """
    maisons = {
        "Gryffondor": 0,
        "Serpentard": 0,
        "Poufsouffle": 0,
        "Serdaigle": 0
    }
    print(actualiser_points_maison(maisons, "Serdaigle", 8))
    print(actualiser_points_maison(maisons, "Poufsouffle", -3))
    """