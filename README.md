# Maze Solver

**Maze Solver** est un programme écrit en Python permettant de résoudre un labyrinthe représenté sous forme de grille. Il utilise l'algorithme de recherche en largeur (Breadth-First Search — BFS) pour déterminer le chemin le plus court entre une position de départ et une position d'arrivée.

Le projet est développé progressivement, avec pour objectif de passer d'un solveur algorithmique à une application graphique permettant de créer, visualiser et résoudre des labyrinthes personnalisés.

## Fonctionnement

Le labyrinthe est représenté par une grille bidimensionnelle dans laquelle chaque cellule correspond à une position.

Deux valeurs sont utilisées :

| Valeur | Description |
|---|---|
| `0` | Passage libre |
| `1` | Mur (cellule inaccessible) |

À partir d'une position initiale, le programme examine les quatre directions de déplacement possibles : haut, bas, gauche et droite.

Une cellule peut être explorée si elle se trouve dans les limites de la grille, si elle n'est pas un mur et si elle n'a pas déjà été visitée.

### Algorithme de résolution

Le solveur repose sur Breadth-First Search (BFS). Cet algorithme explore les positions accessibles par ordre de distance depuis le point de départ.

Son implémentation utilise trois structures de données :

- `deque` : conserve les positions en attente d'exploration.
- `set` : mémorise les positions déjà visitées.
- `dict` : enregistre les prédécesseurs nécessaires à la reconstruction du chemin.

Une fois la destination atteinte, le programme remonte les prédécesseurs pour reconstruire le chemin parcouru.

BFS garantit un chemin comportant le nombre minimal de déplacements lorsque les déplacements ont tous le même coût.

## Exemple de représentation

```python
labyrinthe = [
    [1, 1, 1, 1, 1],
    [1, 0, 0, 0, 1],
    [1, 0, 1, 0, 1],
    [1, 0, 0, 0, 1],
    [1, 1, 1, 1, 1]
]
```

Dans cet exemple, les cellules contenant `0` sont accessibles, tandis que celles contenant `1` constituent des obstacles.

La grille initiale du projet comporte 26 lignes et 37 colonnes.

## Structure du projet

```text
mazesolver/
│
├── src/
│   └── maze.py
│
├── tests/
│   └── test_solver.py
│
├── screenshots/
│
├── README.md
├── requirements.txt
└── .gitignore
```

| Fichier ou dossier | Rôle |
|---|---|
| `src/maze.py` | Définition et traitement du labyrinthe. |
| `tests/` | Tests automatisés du programme. |
| `screenshots/` | Captures illustrant les résultats. |
| `requirements.txt` | Dépendances du projet. |
| `.gitignore` | Fichiers exclus du suivi Git. |

L'organisation pourra évoluer avec l'ajout de nouveaux modules.

## Installation

Cloner le dépôt :

```bash
git clone https://github.com/Maka-shal/mazesolver.git
```

Accéder au répertoire :

```bash
cd mazesolver
```

Installer les outils de test :

```bash
pip install pytest
```

## Exécution

Lancer le programme :

```bash
python src/maze.py
```

Exécuter les tests :

```bash
pytest -v
```

## Tests

La validation du solveur porte notamment sur les situations suivantes :

- Existence d'un chemin direct.
- Présence de plusieurs changements de direction.
- Absence de solution.
- Départ et arrivée identiques.
- Coordonnées invalides ou hors limites.
- Départ ou arrivée sur une cellule inaccessible.

L'objectif est de garantir que le programme traite correctement aussi bien les situations ordinaires que les cas particuliers.

## Évolutions prévues

Le développement ne se limite pas à la résolution d'une grille prédéfinie. Les prochaines évolutions visent à rendre le programme utilisable à travers une interface graphique.

Les fonctionnalités envisagées sont :

1. **Interface graphique avec Tkinter** : présenter le labyrinthe dans une fenêtre interactive.
2. **Création de grilles personnalisées** : permettre de choisir le nombre de lignes et de colonnes.
3. **Configuration des cellules** : définir les passages et les murs directement depuis l'interface.
4. **Définition du départ et de l'arrivée** : laisser l'utilisateur choisir les deux positions.
5. **Visualisation de la solution** : afficher le chemin calculé sur la grille.
6. **Génération de labyrinthes** : créer automatiquement de nouvelles configurations.
7. **Comparaison algorithmique** : étudier les différences entre BFS, DFS et A*.

## Technologies

- Python
- Pytest
- Git
- GitHub
- Tkinter (prévu pour l'interface graphique)

## Auteur

**Maka-shal**

GitHub : https://github.com/Maka-shal

Dépôt : https://github.com/Maka-shal/mazesolver

---

*Maze Solver est un projet personnel de développement logiciel consacré à la recherche de chemin, aux algorithmes de parcours et à la programmation Python.*