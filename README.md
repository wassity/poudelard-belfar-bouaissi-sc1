# 🪄 Projet **Poudelard : L'Art de coder comme un sorcier**

## 1. Présentation Générale

##  Description

Bienvenue dans un jeu narratif interactif codé en **Python**  basé sur le thème
d'Harry Potter où on accompagne un jeune sorcier lors de sa **première année à Poudelard**
.\
Les choix de l'utilisateur influencent sa maison, ses attributs et son parcours.

------------------------------------------------------------------------

## 👥 Contributeurs

-    **BELFAR Mohammed - wassity**
-    **BOUAISSI Malik - mlk0622**

------------------------------------------------------------------------

## ⚙️ Installation

### 🔁 Cloner le dépôt

``` bash
git clone https://github.com/wassity/poudelard-belfar-bouaissi-sc1.git
```

------------------------------------------------------------------------

## ▶️ Utilisation

### 🎮 Lancer le jeu

Dans le dossier cloné, exécuter :

``` bash
python main.py
```

------------------------------------------------------------------------

##  Fonctionnalités Principales

###  Création de Personnage

-   Personnalisation du **nom** et **prénom**
-   Définition des attributs :
    -    Courage
    -    Intelligence
    -    Loyauté
    -    Ambition

###  Sauvegarde & Chargement (JSON)

-   Gestion de :
    -    Inventaire
    -    Sorts
    -    Animaux de compagnie

-   Extraction de données stockées dans des fichiers externes JSON

###  Aventure Narrative

-   **Chapitre 1** :  Reception de la lettre de Poudelard, rencontre avec Hagrid,
    achats sur le Chemin de Traverse
-   **Chapitre 2** :  Voyage dans le Poudlard Express (interactions avec Ron, Hermione,
    Drago) et Cérémonie de répartition de maison
-   **Chapitre 3** :  Apprentissage aléatoire de sortilèges et Quiz
    de magie interactif
-   **Chapitre 4** :  Simulation complète d'un match de Quidditch
    (rôle d'Attrapeur, gestion des scores, capture du Vif d'Or)

###  Gestion des Maisons

-   Système dynamique de points évoluant selon les décisions et les résultats du match
-   Les décisions influencent votre maison

------------------------------------------------------------------------

## 2. Journal de Bord

###  Semaine 1 --- Fondations

-   Mise en place de l'architecture du projet et du dépôt Git.
-   Implémentation du fichier utils/input_utils.py afin de créer des outils qui sécurisent toutes les saisies.
-   Fonction spéciale `printe` qui permet de choisir si on veut une impression plus aérée a l'écran ou print à la ligne avec un simple argument
-   Développement du Chapitre 1 et du système de création de personnage (univers/personnage.py)

###  Semaine 2 --- Maisons & Voyage

-   Création de la logique de répartition des maisons (`univers/maison.py`).
-   Implémentation du Chapitre 2 (Poudlard Express et Choixpeau).
-   Intégration du fichier `data/maisons.json`

###  Semaine 3 --- Magie & Choix du Quidditch

-   Développement du Chapitre 3 : système d'apprentissage de sorts et lecture du fichier `data/sorts.json`
-   Création du Quiz de magie.
-   Dépôt intermédiaire validé ✅

###  Semaine 4 --- Finalisation

-   Implémentation du Chapitre 4 : Moteur de jeu pour le Quidditch (attaques, défense, Vif d'Or).
-   Tests globaux & nettoyage du code
-   Rédaction finale du README
-   Dépôt Final validé ✅

------------------------------------------------------------------------

##  Répartition des Tâches

Répartition des taches moitié/moitié sur chaque fichier

### Mohammed BELFAR

-   Assemblage des niveaux (`main.py`, `menu.py`)
-   Moitié des fichiers outils de base
-   Moitié des Chapitres 1, 2, 3 et 4
-   Tests & validation des scénarios

### Malik BOUAISSI

-   L'autre moitié des fichiers outils de base
-   L'autre moitié des Chapitres 1, 2, 3 et 4
-   Tests & validation des scénarios
-   Rédaction du ReadMe


------------------------------------------------------------------------

## 3.️ Contrôle, Tests et Validation

###  Gestion des Entrées et Erreurs

Le fichier `utils/input_utils.py` permet d'éviter les erreurs de saisie de l'utilisateur :
-   **Saisie de texte `demander_texte()` :** Utilisation de .strip() pour nettoyer les espaces. Une boucle while empêche la validation de chaînes vides.
-   **Saisie de nombres `demander_nombre()` :** Conversion sécurisée des entrées. Gestion des bornes (min_val, max_val) : le programme redemande la saisie tant que la valeur n'est pas dans l'intervalle requis. Protection contre les entrées non numériques (lettres, symboles) pour éviter le crash du programme.

Menus `demander_choix` :
- Affiche dynamiquement les options et valide que le numéro choisi correspond à une option existante.

------------------------------------------------------------------------

##  Bugs connus

✅ Aucun bug bloquant n'a été identifié.

------------------------------------------------------------------------

##  Stratégies de Test

###  Tests Unitaires

- Vérification individuelle des fonctions du dossier utils (par ex: entrer "aaa" quand un nombre est attendu).

###  Environnement de Test pour chaque chapitre

- `if __name__ == '__main__':` à chaque Chapitre afin de s'assurer de la bonne fonctionalité de chacune des fonctions

###  Tests d'Intégration

-   **Chapitre 1** : Tentative d'achat sans argent suffisant -> Vérification du Game Over.
-   **Chapitre 2** : Vérification que les choix dans le train modifient bien les attributs (Courage, etc.) via afficher_personnage.
-   **Chapitre 3** : Vérification que les sorts appris sont bien ajoutés à la liste sans doublons.
-   **Chapitre 4** : Simulation de plusieurs matchs de Quidditch pour vérifier que le score s'incrémente correctement et que la capture du Vif d'Or termine bien la partie.



