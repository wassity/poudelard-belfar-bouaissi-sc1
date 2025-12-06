import sys
import time
import json
import random

def demander_texte(message):
    ''' la fonction prend un message en argument et l'adresse a l'utilisateur pour recuperer sa reponse
    et verifie qu'il ne sagit pas d'une reponse vide ou d'un espace '''
    resultat = str(input(message))
    resultat.strip()
    while resultat=='' :
        resultat = str(input(message))
    return resultat

def demander_choix(message, options):
    '''La fonction affiche une liste d'options numérotées à l'utilisateur et lui demande de faire un choix.
    Elle assure la validation de la saisie : si l'entrée n'est pas numérique ou est hors de l'intervalle des options proposées,
    elle redemande le choix jusqu'à ce qu'une réponse correcte soit fournie.
    Une fois la saisie validée, la fonction retourne la valeur choisie.'''
    printe(message, 1)
    j=1
    for i in range (len(options)) :
        printe(f"{j} . {options[i]}", 1)
        j=j+1
    n = demander_nombre('Votre choix : ', 1, len(options))
    j=1
    for i in range (len(options)) :
        if n == j :
            return options[i]
        j=j+1


def demander_nombre(message, min_val=None, max_val=None):
    est_nombre_valide = False

    while est_nombre_valide == False:
        printe(message, 0)
        nombre = input().strip()
        est_format_valide = True
        if nombre == "": #cas d'une réponse vide
            printe("Veuillez saisir quelque chose...", 1)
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
            printe("Veuillez saisir uniquement des chiffres !", 1)

        # Vérifier si la valeur est dans les bornes
        if est_format_valide == True:
            if min_val is not None:
                if int(nombre) < min_val:
                    printe("La valeur saisie est trop petite !", 1)
                    est_format_valide = False
            if max_val is not None:
                if int(nombre) > max_val:
                    printe("La valeur saisie est trop grande !", 1)
                    est_format_valide = False

        # Si notre variable nombre survit à tous les tests précédents, elle mérite bien d'etre embauchée en tant qu'integer
        if est_format_valide == True:
            est_nombre_valide = True

    return int(nombre)

def load_fichier(chemin_fichier):
    """
    Cette fonction prend en paramètre le chemin du fichier, l’ouvre en mode lecture (avec l’encodage
    UTF-8 pour bien gérer les caractères spéciaux), lit son contenu au format JSON grâce à
    json.load(), puis renvoie les données sous forme de dictionnaire Python ou de liste, selon la
    structure du fichier JSON
    """
    with open(chemin_fichier, "r", encoding='utf-8') as fichier:
        contenu = json.load(fichier)
    return contenu

def printe(texte,t):
    if t == 1:
        texte += "\n"
    for caractere in texte:
        sys.stdout.write(caractere)
        sys.stdout.flush()
        t=[0.01,0.05,0.03,0.08,0.06]
        time.sleep(random.choice(t))

if __name__ == '__main__':
    print()
    #x = demander_nombre("Choisissez un nombre (1-10): ")
    #print(x)
    x = load_fichier("../data/inventaire.json")
    print(type(x))


