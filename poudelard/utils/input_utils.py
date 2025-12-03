def demander_texte(message) :
    ''' la fonction prend un message en argument et l'adresse a l'utilisateur pour recuperer sa reponse
    et verifie qu'il ne sagit pas d'une reponse vide ou d'un espace '''
    resultat = str(input(message))
    resultat.strip()
    while resultat=='' :
        resultat = str(input(message))
    return resultat

def demander_choix(message, options) :
    '''La fonction affiche une liste d'options numérotées à l'utilisateur et lui demande de faire un choix.
    Elle assure la validation de la saisie : si l'entrée n'est pas numérique ou est hors de l'intervalle des options proposées,
    elle redemande le choix jusqu'à ce qu'une réponse correcte soit fournie.
    Une fois la saisie validée, la fonction retourne la valeur choisie.'''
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



if __name__ == '__main__':
    print(demander_texte('entre'))
    print(demander_choix('entre',['oui', 'non'])
