
# from collections import deque
# from maze import obtenir_voisins


# def reconstruire_chemin(predecesseur, arrivee):

#     if arrivee not in predecesseur:
#         return None

#     chemin = []

#     position = arrivee

#     while position is not None:

#         chemin.append(position)

#         position = predecesseur[position]

#     chemin.reverse()

#     return chemin


# def solveur_bfs(labyrinthe, depart, arrivee):

#     # 1. Vérifier les positions
#     nombre_lignes = len(labyrinthe)
#     nombre_colonnes = len(labyrinthe[0])

#     for ligne, colonne in (depart, arrivee):

#         if not (0 <= ligne < nombre_lignes
#                 and 0 <= colonne < nombre_colonnes):
#             return None

#         if labyrinthe[ligne][colonne] != "0":
#             return None

#     # 2. Initialiser la file
#     file = deque([depart])

#     # 3. Enregistrer les cases visitées
#     visites = {depart}

#     # 4. Enregistrer les prédécesseurs
#     predecesseur = {depart: None}

#     # 5. Explorer le labyrinthe
#     while file:

#         courant = file.popleft()

#         # Vérifier si la sortie est trouvée
#         if courant == arrivee:
#             return reconstruire_chemin(predecesseur, arrivee)

#         # Explorer les voisins accessibles
#         voisins = obtenir_voisins(labyrinthe, courant)

#         for voisin in voisins:

#             if voisin not in visites:

#                 visites.add(voisin)

#                 predecesseur[voisin] = courant

#                 file.append(voisin)

#     # Aucun chemin trouvé
#     return None

from collections import deque


def trouver_chemin(grille, depart, arrivee):

    if not grille or not grille[0]:
        raise ValueError("La grille est vide.")

    lignes = len(grille)
    colonnes = len(grille[0])

    if any(len(ligne) != colonnes for ligne in grille):
        raise ValueError("La grille doit être rectangulaire.")

    def est_valide(position):

        ligne, colonne = position

        return (
            0 <= ligne < lignes
            and 0 <= colonne < colonnes
        )

    def est_passage(position):

        ligne, colonne = position

        return grille[ligne][colonne] in (0, "0")

    if not est_valide(depart):
        raise ValueError("Départ invalide.")

    if not est_valide(arrivee):
        raise ValueError("Arrivée invalide.")

    if not est_passage(depart):
        raise ValueError("Le départ est sur un mur.")

    if not est_passage(arrivee):
        raise ValueError("L'arrivée est sur un mur.")

    # BFS pour trouver le chemin le plus court

    file = deque([depart])

    visites = {depart}

    predecesseur = {
        depart: None
    }

    # Les quatre déplacements possibles.
    directions = [
        (-1, 0),  # Haut
        (1, 0),   # Bas
        (0, -1),  # Gauche
        (0, 1)    # Droite
    ]

    while file:

        position = file.popleft()

        if position == arrivee:
            break

        ligne, colonne = position

        for dl, dc in directions:

            voisin = (
                ligne + dl,
                colonne + dc
            )

            if (
                est_valide(voisin)
                and voisin not in visites
                and est_passage(voisin)
            ):

                visites.add(voisin)

                predecesseur[voisin] = position

                file.append(voisin)


    if arrivee not in predecesseur:
        return None

    # Reconstruire le chemin.

    chemin = []

    position = arrivee

    while position is not None:

        chemin.append(position)

        position = predecesseur[position]

    chemin.reverse()

    return chemin
