# Générer le rapport depuis le dossier Markdown

Le script lit le fichier UTF-8 dossier/rapport.md, place les captures depuis ce même dossier et produit Rapport-4.pdf dans le dossier courant du projet. Les chemins par défaut sont calculés depuis l’emplacement de generer.py.

## Installation sous Windows

Avec Python 3 et les polices Calibri de Windows, ouvrir PowerShell à la racine du dossier décompressé et exécuter les commandes suivantes, une à la fois.

~~~powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r outil\requirements.txt
.\.venv\Scripts\python.exe outil\generer.py dossier\rapport.md Rapport-4.pdf
~~~

Sous Linux, installer DejaVu Sans et les deux dépendances du fichier requirements.txt dans un environnement Python, puis lancer python outil/generer.py dossier/rapport.md Rapport-4.pdf. Les polices peuvent changer les retours à la ligne.

## Rédiger une page

- Commencer chaque page par un titre de niveau 1. La première page reçoit la couverture du rapport.
- Isoler trois tirets sur une ligne entre deux pages. Chaque ligne de texte représente un paragraphe.
- Utiliser deux dièses pour un sous-titre.
- Pour un tableau, utiliser des barres verticales avec une ligne de séparation juste après les en-têtes.
- Délimiter les commandes par trois tildes sur deux lignes séparées.
- Écrire les images sous la forme ![Légende](fichier.png) avec un chemin relatif au Markdown.

Le programme prend en charge les conventions du rapport 4. La couverture, les couleurs et les pieds de page sont personnalisés pour ce projet. Si une page dépasse la marge, la génération indique son numéro. Déplacer alors un paragraphe sur une nouvelle page et relancer la commande.
