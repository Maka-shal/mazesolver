
import tkinter as tk
from tkinter import ttk, messagebox

from solver import trouver_chemin


class MazeSolver:

    def __init__(self, fenetre):

        self.fenetre = fenetre

        self.fenetre.title("Maze Solver - Recherche de chemin")
        self.fenetre.geometry("1000x750")
        self.fenetre.minsize(700, 500)

        self.taille_cellule = 25

        self.grille = []
        self.lignes = 0
        self.colonnes = 0

        self.depart = None
        self.arrivee = None

        self.chemin = []

        self.mode = tk.StringVar(value="mur")

        self.construire_interface()

    def construire_interface(self):

        titre = ttk.Label(
            self.fenetre,
            text="MAZE SOLVER",
            font=("Arial", 22, "bold")
        )

        titre.pack(pady=10)

        panneau = ttk.Frame(self.fenetre)
        panneau.pack(pady=10)

        ttk.Label(panneau, text="Lignes :").grid(
            row=0, column=0, padx=5
        )

        self.entree_lignes = ttk.Entry(panneau, width=7)
        self.entree_lignes.insert(0, "15")
        self.entree_lignes.grid(row=0, column=1, padx=5)

        ttk.Label(panneau, text="Colonnes :").grid(
            row=0, column=2, padx=5
        )

        self.entree_colonnes = ttk.Entry(panneau, width=7)
        self.entree_colonnes.insert(0, "20")
        self.entree_colonnes.grid(row=0, column=3, padx=5)

        bouton_creer = ttk.Button(
            panneau,
            text="Créer la grille",
            command=self.creer_grille
        )

        bouton_creer.grid(row=0, column=4, padx=5)

        modes = ttk.LabelFrame(
            self.fenetre,
            text="Outils de dessin"
        )

        modes.pack(pady=10)

        outils = [
            ("Mur", "mur"),
            ("Passage", "passage"),
            ("Départ", "depart"),
            ("Arrivée", "arrivee")
        ]

        for texte, valeur in outils:

            ttk.Radiobutton(
                modes,
                text=texte,
                variable=self.mode,
                value=valeur
            ).pack(side=tk.LEFT, padx=10, pady=5)

        boutons = ttk.Frame(self.fenetre)
        boutons.pack(pady=5)

        ttk.Button(
            boutons,
            text="Résoudre",
            command=self.resoudre
        ).pack(side=tk.LEFT, padx=5)

        ttk.Button(
            boutons,
            text="Réinitialiser",
            command=self.reinitialiser
        ).pack(side=tk.LEFT, padx=5)

        self.message = ttk.Label(
            self.fenetre,
            text="Crée une grille pour commencer.",
            font=("Arial", 11)
        )

        self.message.pack(pady=5)

        cadre = ttk.Frame(self.fenetre)
        cadre.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.canvas = tk.Canvas(
            cadre,
            background="white"
        )

        barre_verticale = ttk.Scrollbar(
            cadre,
            orient=tk.VERTICAL,
            command=self.canvas.yview
        )

        barre_horizontale = ttk.Scrollbar(
            cadre,
            orient=tk.HORIZONTAL,
            command=self.canvas.xview
        )

        self.canvas.configure(
            yscrollcommand=barre_verticale.set,
            xscrollcommand=barre_horizontale.set
        )

        self.canvas.grid(row=0, column=0, sticky="nsew")

        barre_verticale.grid(row=0, column=1, sticky="ns")

        barre_horizontale.grid(row=1, column=0, sticky="ew")

        cadre.rowconfigure(0, weight=1)
        cadre.columnconfigure(0, weight=1)

        self.canvas.bind(
            "<Button-1>",
            self.cliquer_cellule
        )

    def creer_grille(self):

        try:

            lignes = int(self.entree_lignes.get())
            colonnes = int(self.entree_colonnes.get())

            if not (2 <= lignes <= 60 and 2 <= colonnes <= 60):
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Erreur",
                "Entre des dimensions entières entre 2 et 60."
            )

            return

        self.lignes = lignes
        self.colonnes = colonnes

        self.grille = [
            [0 for _ in range(colonnes)]
            for _ in range(lignes)
        ]

        self.depart = None
        self.arrivee = None
        self.chemin = []

        self.dessiner_grille()

        self.message.config(
            text="Grille créée. Choisis les outils pour dessiner."
        )

    def dessiner_grille(self):

        self.canvas.delete("all")

        taille = self.taille_cellule

        for ligne in range(self.lignes):

            for colonne in range(self.colonnes):

                x1 = colonne * taille
                y1 = ligne * taille

                x2 = x1 + taille
                y2 = y1 + taille

                couleur = "white"

                if self.grille[ligne][colonne] == 1:
                    couleur = "black"

                if (ligne, colonne) in self.chemin:
                    couleur = "lightgreen"

                if (ligne, colonne) == self.depart:
                    couleur = "dodgerblue"

                if (ligne, colonne) == self.arrivee:
                    couleur = "tomato"

                self.canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill=couleur,
                    outline="gray"
                )

        largeur = self.colonnes * taille
        hauteur = self.lignes * taille

        self.canvas.configure(
            scrollregion=(0, 0, largeur, hauteur)
        )

    def cliquer_cellule(self, event):

        if not self.grille:
            return

        x = self.canvas.canvasx(event.x)
        y = self.canvas.canvasy(event.y)

        colonne = int(x // self.taille_cellule)
        ligne = int(y // self.taille_cellule)

        if not (
            0 <= ligne < self.lignes
            and 0 <= colonne < self.colonnes
        ):
            return

        position = (ligne, colonne)

        mode = self.mode.get()

        if mode == "mur":

            self.grille[ligne][colonne] = 1

            if position == self.depart:
                self.depart = None

            if position == self.arrivee:
                self.arrivee = None

        elif mode == "passage":

            self.grille[ligne][colonne] = 0

        elif mode == "depart":

            if self.grille[ligne][colonne] == 1:
                self.message.config(
                    text="Le départ doit être sur un passage."
                )
                return

            self.depart = position

        elif mode == "arrivee":

            if self.grille[ligne][colonne] == 1:
                self.message.config(
                    text="L'arrivée doit être sur un passage."
                )
                return

            self.arrivee = position

        self.chemin = []

        self.dessiner_grille()

        self.message.config(text="Grille modifiée.")

    def resoudre(self):

        if not self.grille:
            messagebox.showwarning(
                "Attention",
                "Crée d'abord une grille."
            )
            return

        if self.depart is None or self.arrivee is None:
            messagebox.showwarning(
                "Attention",
                "Sélectionne un départ et une arrivée."
            )
            return

        dl, dc = self.depart
        al, ac = self.arrivee

        self.grille[dl][dc] = 0
        self.grille[al][ac] = 0

        # Appeler l'algorithme BFS.
        resultat = trouver_chemin(
            self.grille,
            self.depart,
            self.arrivee
        )

        self.chemin = resultat if resultat is not None else []

        self.dessiner_grille()

        if resultat is None:

            self.message.config(
                text="Aucun chemin n'a été trouvé."
            )

        else:

            nombre_deplacements = len(resultat) - 1

            self.message.config(
                text=f"Chemin trouvé ! {nombre_deplacements} déplacements."
            )


    def reinitialiser(self):

        if not self.grille:
            return

        self.grille = [
            [0 for _ in range(self.colonnes)]
            for _ in range(self.lignes)
        ]

        self.depart = None
        self.arrivee = None
        self.chemin = []

        self.dessiner_grille()

        self.message.config(
            text="Grille réinitialisée."
        )
