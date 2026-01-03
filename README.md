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
<img width="2350" height="1237" alt="Capture d&#39;écran 2026-01-03 215336" src="https://github.com/user-attachments/assets/da51bbdc-8e4f-4fc4-abbf-ce6edfead5da" />
<img width="2541" height="1462" alt="Capture d&#39;écran 2026-01-03 215229" src="https://github.com/user-attachments/assets/f9184271-ff5b-44bb-8c10-e310a300487a" />
<img width="1914" height="1012" alt="Capture d&#39;écran 2026-01-03 215050" src="https://github.com/user-attachments/assets/f1f9de47-e1ea-4e98-9bfb-023e88444971" />
<img width="2708" height="891" alt="Capture d&#39;écran 2026-01-03 213514" src="https://github.com/user-attachments/assets/61ed364f-7622-47a1-af6c-f732339b19a5" />

###  Environnement de Test pour chaque chapitre

- `if __name__ == '__main__':` à chaque Chapitre afin de s'assurer de la bonne fonctionalité de chacune des fonctions
- La fonction "lancer_chapitreX" permet de tester le bon fonctionnement de chauqe chapitre dans son ensemble et necessite le lancement du chapitre précedent dans certain cas 

###  Teste pour chaque fichier d'univers
Fichier maison :
<img width="2064" height="1144" alt="Capture d&#39;écran 2026-01-03 215716" src="https://github.com/user-attachments/assets/65024a06-3015-4e00-85cb-ed6891f5c047" />
Fichier personnages :
<img width="2668" height="1435" alt="Capture d&#39;écran 2026-01-03 220317" src="https://github.com/user-attachments/assets/4ebc50b7-68cc-4d73-a816-8a71f2fb0176" />

###  Tests d'Intégration

-   **Chapitre 1** : Tentative d'achat sans argent suffisant -> Vérification du Game Over.
  <img width="1714" height="651" alt="Capture d&#39;écran 2026-01-03 221051" src="https://github.com/user-attachments/assets/4f0a2b2d-5fd0-4a7d-bde5-34e00afd0041" />
  
-   **Chapitre 2** : Vérification que les choix dans le train modifient bien les attributs (Courage, etc.) via afficher_personnage.
  <img width="1682" height="1449" alt="Capture d&#39;écran 2026-01-03 221450" src="https://github.com/user-attachments/assets/660de39f-4907-484a-9428-adb5936f5044" />

-   **Chapitre 3** : Vérification que les sorts appris sont bien ajoutés à la liste sans doublons.
  <img width="1682" height="1449" alt="Capture d&#39;écran 2026-01-03 221450" src="https://github.com/user-attachments/assets/c8ee9633-6fee-4206-8038-c3a28f190525" />

-   **Chapitre 4** : Simulation de plusieurs matchs de Quidditch pour vérifier que le score s'incrémente correctement et que la capture du Vif d'Or termine bien la partie.
  <img width="1476" height="1280" alt="Capture d&#39;écran 2026-01-03 222028" src="https://github.com/user-attachments/assets/44c8bd5e-7738-4140-890c-c042af83f5fa" />




