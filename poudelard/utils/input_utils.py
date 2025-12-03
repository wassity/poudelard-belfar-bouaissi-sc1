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


def demander_nombre(message, min_val=None, max_val=None):
    """
    Demande un nombre entier à l'utilisateur, vérifie sa validité (conversion manuelle)
    et s'assure qu'il est dans les bornes spécifiées.
    """
    while True:
        saisie = input(message)

        # --- ÉTAPE 1 : Vérification que la chaîne est un entier valide ---
        est_valide = True

        # Vérification si la saisie est vide
        if not saisie:
            est_valide = False
        else:
            index_depart = 0
            # Gestion du signe négatif
            if saisie[0] == '-':
                if len(saisie) == 1:  # Si c'est juste "-", c'est invalide
                    est_valide = False
                else:
                    index_depart = 1  # On commencera à lire les chiffres après le '-'

            # Parcours caractère par caractère
            for i in range(index_depart, len(saisie)):
                char = saisie[i]
                # On vérifie si le caractère est bien un chiffre entre '0' et '9'
                if not ('0' <= char <= '9'):
                    est_valide = False
                    break

        if not est_valide:
            print("Erreur : Ce n'est pas un nombre entier valide.")
            continue  # On redemande la saisie

        # --- ÉTAPE 2 : Conversion manuelle (Astuce du grimoire) ---
        nombre = 0
        signe = 1
        index_depart = 0

        if saisie[0] == '-':
            signe = -1
            index_depart = 1

        for i in range(index_depart, len(saisie)):
            # Conversion ASCII : le code de '0' est 48.
            # ord('5') - ord('0') donne l'entier 5.
            valeur_chiffre = ord(saisie[i]) - ord('0')
            # On décale les anciens chiffres vers la gauche (*10) et on ajoute le nouveau
            nombre = nombre * 10 + valeur_chiffre

        nombre = nombre * signe

        # --- ÉTAPE 3 : Vérification des bornes (min_val et max_val) ---
        hors_limites = False
        if min_val is not None and nombre < min_val:
            hors_limites = True
        if max_val is not None and nombre > max_val:
            hors_limites = True

        if hors_limites:
            # On affiche le message d'erreur comme dans l'exemple
            print(f"Veuillez entrer un nombre entre {min_val} et {max_val}.")
        else:
            # Tout est bon, on retourne le nombre
            return nombre


# --- Test du code (basé sur l'exemple de l'image) ---
if __name__ == "__main__":
    choix = demander_nombre("Niveau de courage (1-10) : ", 1, 10)
    # Note : Le dernier print ci-dessous simule l'affichage final après le retour de la fonction
    print(f"Niveau de courage (1-10) : {choix}")

if __name__ == '__main__':
    print(demander_texte('entre'))
    print(demander_choix('entre',['oui', 'non'])
