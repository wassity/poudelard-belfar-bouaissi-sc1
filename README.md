# 🪄 Projet Poudelard : L'Art de coder comme un sorcier

---

# 📝 Description brève

Dans ce jeu on accompagne un jeune sorcier dans le monde d'Harry Potter au sein de sa première année à Poudelard

---

# 👥 Contributeurs

* BELFAR Mohammed
* BOUAISSI Malik

---

# ⚙️ Installation

## 🔁 Cloner le repository

```bash
git clone https://github.com/wassity/poudelard-belfar-bouaissi-sc1.git
```

---

# ▶️ Utilisation

## Lancer le jeu :

### Dans le dossier cloné executer la commande suivante :

```bash
python main.py
```


✨ Fonctionnalités Principales
Création de Personnage : Personnalisation du nom, prénom et définition des attributs (Courage, Intelligence, Loyauté, Ambition).

Système de Sauvegarde/Chargement (JSON) : Gestion de l'inventaire, des sorts et des animaux de compagnie via des fichiers externes.

Aventure Narrative :

Chapitre 1 : Réception de la lettre, rencontre avec Hagrid et achats sur le Chemin de Traverse.

Chapitre 2 : Voyage dans le Poudlard Express (interactions avec Ron, Hermione, Drago) et Cérémonie de Répartition (Choixpeau magique).

Chapitre 3 : Apprentissage aléatoire de sortilèges et Quiz de magie interactif.

Chapitre 4 : Simulation complète d'un match de Quidditch (rôle d'Attrapeur, gestion des scores, capture du Vif d'Or).

Gestion des Maisons : Système de points dynamique évoluant selon les réponses aux quiz et les résultats des matchs.

📔 Journal de Bord
📅 Chronologie du Projet
Ce journal retrace les étapes clés du développement selon le planning du Ministère de la Magie.

Semaine 1 (Fondations) :

Mise en place de l'architecture du projet et du dépôt Git.

Implémentation du module critique utils/input_utils.py pour sécuriser toutes les saisies.

Ajout d’un fonction « printe » qui rend le jeux plus réel et plus sympa.

Développement du Chapitre 1 et du système de création de personnage (univers/personnage.py).

Semaine 2 (Maisons et Voyage) :

Création de la logique de répartition des maisons (univers/maison.py).

Implémentation du Chapitre 2 (Poudlard Express et Choixpeau).

Intégration du fichier data/maisons.json.

Semaine 3 (Magie et Quidditch) :

Développement du Chapitre 3 : système d'apprentissage de sorts et lecture du fichier data/sorts.json.

Création du Quiz de magie.

Dépôt intermédiaire validé.

Semaine 4 (Finalisation) :

Implémentation du Chapitre 4 : Moteur de jeu pour le Quidditch (attaques, défense, Vif d'Or).

Tests globaux et nettoyage du code.

Rédaction finale du README.

👥 Répartition des Tâches
Mohammed BELFAR :

Gestion de l'architecture globale (main.py, menu.py).

Développement des Chapitres 1, 3 et 4 (Achats et Sorts).

Gestion des fichiers JSON (inventaire, sorts).

Tests et validation des scénarios.

Malik BOUAISSI :

Implémentation de l'univers (personnage.py, maison.py).

Développement des Chapitres 2 et 4 (Répartition et Quidditch).

Gestion de la logique des scores et des attributs.

Implémentation des utilitaires d'entrée (input_utils.py).

✅ Contrôle, Tests et Validation
🛡️ Gestion des Entrées et Erreurs
Le module utils/input_utils.py assure la robustesse du programme face aux erreurs de l'utilisateur :

Saisie de texte (demander_texte) : Utilisation de .strip() pour nettoyer les espaces. Une boucle while empêche la validation de chaînes vides.

Saisie de nombres (demander_nombre) :

Conversion sécurisée des entrées.

Gestion des bornes (min_val, max_val) : le programme redemande la saisie tant que la valeur n'est pas dans l'intervalle requis.

Protection contre les entrées non numériques (lettres, symboles) pour éviter le crash du programme.

Menus (demander_choix) : Affiche dynamiquement les options et valide que le numéro choisi correspond à une option existante.

🐛 Bugs connus
À ce jour, aucun bug bloquant n'a été identifié.

🧪 Stratégies de Test
Les tests ont été effectués manuellement à chaque étape du développement :

Tests Unitaires (Fonctionnels) : Vérification individuelle des fonctions du dossier utils (ex: entrer "aaa" quand un nombre est attendu).

Tests d'Intégration (Chapitres) :

Chapitre 1 : Tentative d'achat sans argent suffisant -> Vérification du Game Over.

Chapitre 2 : Vérification que les choix dans le train modifient bien les attributs (Courage, etc.) via afficher_personnage.

Chapitre 3 : Vérification que les sorts appris sont bien ajoutés à la liste sans doublons.

Chapitre 4 : Simulation de plusieurs matchs de Quidditch pour vérifier que le score s'incrémente correctement et que la capture du Vif d'Or termine bien la partie.

Si vous le souhaitez, je peux vous aider à intégrer le lien du repository ou les instructions de clonage dans une section spécifique pour compléter le document.
