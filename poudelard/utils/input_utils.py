import sys
import time
import json
import random

def demander_texte(message):

    resultat = str(input(message))
    resultat.strip()
    while resultat=='' :
        resultat = str(input(message))
        resultat.strip()
    return resultat

def demander_choix(message, options):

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
        if nombre == "":
            printe("Veuillez saisir quelque chose...", 1)
            est_format_valide = False
        elif nombre == "-":
            est_format_valide = False
        elif nombre[0] == "-" and len(nombre) >= 1:
            for chiffre in nombre[1:]:
                if ord(chiffre) - ord('0') < 0 or ord(chiffre) - ord('0') > 9:
                    est_format_valide = False
        else:
            for chiffre in nombre:
                if ord(chiffre) - ord('0') < 0 or ord(chiffre) - ord('0') > 9:
                    est_format_valide = False

        if est_format_valide == False:
            printe("Veuillez saisir uniquement des chiffres !", 1)

        if est_format_valide == True:
            if min_val is not None:
                if int(nombre) < min_val:
                    printe("La valeur saisie est trop petite !", 1)
                    est_format_valide = False
            if max_val is not None:
                if int(nombre) > max_val:
                    printe("La valeur saisie est trop grande !", 1)
                    est_format_valide = False

        if est_format_valide == True:
            est_nombre_valide = True

    return int(nombre)

def load_fichier(chemin_fichier):
    with open(chemin_fichier, "r", encoding='utf-8') as fichier:
        contenu = json.load(fichier)
    return contenu

def printe(texte,t):
    if t == 1:
        texte += "\n\n"
    for caractere in texte:
        sys.stdout.write(caractere)
        sys.stdout.flush()
        t=[0.01,0.05,0.03,0.08,0.06]
        time.sleep(random.choice(t))

if __name__ == '__main__':
    print()

    x = load_fichier("../data/inventaire.json")
    print(type(x))


