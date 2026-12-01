
from collections import deque
from random import randint

def labyrinthe ():
    grille = [
    "1111111111111111111111111111111111111",
    "1010000010000000001000000010100000000",
    "1011111010101111101011111110111111101",
    "1000101000100000100000001010000000101",
    "1010101110111110101111101010111111101",
    "1010000010100010101111101000011111101",
    "1011000010100110101000101000000000101",
    "1011101010101110101010101011111011101",
    "1000101010101000001010101010001010101",
    "1010101010101111101010101010111010101",
    "1010101010000000101010101010001000101",
    "1010101110111110101010101011101110101",
    "1010101000111110100010101011100110101",
    "1010101000100010100010101010000010101",
    "1010101010111010111110101010101010101",
    "1010100010001010000010001010101010101",
    "1010111111111010101111111010101010101",
    "1010000000000010101000000000101010001",
    "1011111111111110101011111111101010001",
    "1011111111111100101011111111101011111",
    "1000000010000000101000100000101010001",
    "1111111010111110101111101110101010111",
    "1000001010100010100000000010101000001",
    "1011111010111010111111111010101111101",
    "0000000010000010000000100010001111001",
    "1111111111111111111111111111111111111"
    ]
    return grille

def verification_grille (une_liste):
    dim_lignes = len(une_liste)
    dim_colonnes = len(une_liste[0])

    print ("Dimensions de la grille : ", dim_lignes, "lignes et", dim_colonnes, "colonnes")

def affiche_labyrinthe (une_liste):
    for ligne in une_liste:
        for case in ligne:
            print (case ,end= "")
        print ()


# verification_grille(labyrinthe())
# affiche_labyrinthe (labyrinthe())



def obtenir_voisins(labyrinthe, position):

    ligne, colonne = position

    directions = [
        (-1, 0),  # Haut
        (1, 0),   # Bas
        (0, -1),  # Gauche
        (0, 1)    # Droite
    ]

    voisins = []

    nombre_lignes = len(labyrinthe)
    nombre_colonnes = len(labyrinthe[0])

    for dl, dc in directions:

        nouvelle_ligne = ligne + dl
        nouvelle_colonne = colonne + dc

        if (0 <= nouvelle_ligne < nombre_lignes
            and 0 <= nouvelle_colonne < nombre_colonnes):

            if labyrinthe[nouvelle_ligne][nouvelle_colonne] == "0":

                voisins.append((nouvelle_ligne, nouvelle_colonne))

    return voisins

def generate_maze(rows, cols):

    if rows < 2 or cols < 2:
        raise ValueError("Les dimensions doivent être au moins 2.")

    maze = []

    for i in range(rows):
        row = []

        for j in range(cols):
            cell = randint(0, 1)
            row.append(cell)

        maze.append(row)

    maze[0][0] = 0
    maze[rows - 1][cols - 1] = 0

    return maze  

generate_maze(2, 2) 
    
    

