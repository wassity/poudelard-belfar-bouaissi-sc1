def demander_texte(message) :
    ''' la fonction prend un message en argument et l'adresse a l'utilisateur pour recuperer sa reponse
    et verifie qu'il ne sagit pas d'une reponse vide ou d'un espace '''
    resultat = str(input(message))
    resultat.strip()
    while resultat=='' :
        resultat = str(input(message))
    return resultat
if __name__ == '__main__':
    print(demander_texte('entre'))
