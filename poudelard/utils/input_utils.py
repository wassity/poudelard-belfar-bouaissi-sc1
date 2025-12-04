def demander_texte(message) :
    """
    la fonction prend un message en argument et l'adresse a l'utilisateur pour recuperer sa reponse
    et verifie qu'il ne sagit pas d'une reponse vide ou d'un espace
    """
    resultat = str(input(message))
    resultat.strip()
    while resultat=='' :
        resultat = str(input(message))
    return resultat

def demander_choix(message, options) :
    """
    La fonction affiche une liste d'options numérotées à l'utilisateur et lui demande de faire un choix.
    Elle assure la validation de la saisie : si l'entrée n'est pas numérique ou est hors de l'intervalle des options proposées,
    elle redemande le choix jusqu'à ce qu'une réponse correcte soit fournie.
    Une fois la saisie validée, la fonction retourne la valeur choisie.
    """
    print(message)
    j=1
    for i in range (len(options)) :
        print(j,' . ', options[i])
        j=j+1
    n = demander_nombre('Votre choix : ', 1, len(options))
    j=1
    for i in range (len(options)) :
        if n == j :
            return options[i]
        j=j+1


def demander_nombre(message, min_val=None, max_val=None):
    """
    Cette fonction demande à l’utilisateur de saisir un nombre entier. Les bornes min_val et max_val
    sont optionnelles : si elles sont spécifiées, la fonction s’assure que le nombre saisi se situe dans
    l’intervalle défini. Si l’utilisateur entre une valeur non valide ou hors des limites, la fonction
    redemande la saisie jusqu’à obtenir un nombre correct. Elle retourne ensuite le nombre entier
    validé.
    """
    est_nombre_valide = False

    while est_nombre_valide == False:
        nombre = input(message).strip()
        est_format_valide = True

        if nombre == "": #cas d'une réponse vide
            print("Veuillez saisir quelque chose...")
            est_format_valide = False
        elif nombre == "-": #cas d'une réponse  signe moins
            est_format_valide = False
        elif nombre[0] == "-" and len(nombre) >= 1: #Cas d'une réponse avec un nombre potentiellement négatif
            for chiffre in nombre[1:]:
                if ord(chiffre) - ord('0') < 0 or ord(chiffre) - ord('0') > 9:
                    est_format_valide = False
        else: #Cas d'une réponse avec un nombre potentiellement positif
            for chiffre in nombre:
                if ord(chiffre) - ord('0') < 0 or ord(chiffre) - ord('0') > 9:
                    est_format_valide = False
        if est_format_valide == False: #Pour demander à l'utilisateur de renseigner des chiffres
            print("Veuillez saisir uniquement des chiffres !")

        # Vérifier si la valeur est dans les bornes
        if est_format_valide == True:
            if min_val is not None:
                if int(nombre) < min_val:
                    print("La valeur saisie est trop petite !")
                    est_format_valide = False
            if max_val is not None:
                if int(nombre) > max_val:
                    print("La valeur saisie est trop grande !")
                    est_format_valide = False

        # Si notre variable nombre survit à tous les tests précédents, elle mérite bien d'etre embauchée en tant qu'integer
        if est_format_valide == True:
            est_nombre_valide = True

    return int(nombre)




if __name__ == '__main__':
    x = demander_nombre("Choisissez un nombre (1-10): ")
    print(x)
