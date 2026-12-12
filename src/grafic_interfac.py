
import tkinter as tk
from tkinter import ttk, messagebox

from solver import fway


class MazeSolver:

    def __init__(self, windw):

        self.windw = windw

        self.windw.title("Maze Solver - Recherche de chemin")
        self.windw.geometry("1000x750")
        self.windw.minsize(700, 500)

        self.t_cell = 25

        self.grill = []
        self.lign = 0
        self.colon = 0

        self.a_posit = None
        self.z_posit = None

        self.wy = []

        self.mode = tk.StringVar(value="mur")

        self.const_interf()

    def const_interf(self):

        titre = ttk.Label(
            self.windw,
            text="MAZE SOLVER",
            font=("Arial", 22, "bold")
        )

        titre.pack(pady=10)

        ppnn = ttk.Frame(self.windw)
        ppnn.pack(pady=10)

        ttk.Label(ppnn, text="lign :").grid(
            row=0, column=0, padx=5
        )

        self.entree_lign = ttk.Entry(ppnn, width=7)
        self.entree_lign.insert(0, "15")
        self.entree_lign.grid(row=0, column=1, padx=5)

        ttk.Label(ppnn, text="colon :").grid(
            row=0, column=2, padx=5
        )

        self.entree_colon = ttk.Entry(ppnn, width=7)
        self.entree_colon.insert(0, "20")
        self.entree_colon.grid(row=0, column=3, padx=5)

        bouton_creat = ttk.Button(
            ppnn,
            text="Créer la grille",
            command=self.creat_grill
        )

        bouton_creat.grid(row=0, column=4, padx=5)

        modes = ttk.LabelFrame(
            self.windw,
            text="Outils de dessin"
        )

        modes.pack(pady=10)

        outils = [
            ("Mur", "mur"),
            ("Passage", "pass"),
            ("Départ", "a_posit"),
            ("Arrivée", "z_posit")
        ]

        for texte, valeur in outils:

            ttk.Radiobutton(
                modes,
                text=texte,
                variable=self.mode,
                value=valeur
            ).pack(side=tk.LEFT, padx=10, pady=5)

        boutons = ttk.Frame(self.windw)
        boutons.pack(pady=5)

        ttk.Button(
            boutons,
            text="Résoudre",
            command=self.ress
        ).pack(side=tk.LEFT, padx=5)

        ttk.Button(
            boutons,
            text="Réinitialiser",
            command=self.reinit
        ).pack(side=tk.LEFT, padx=5)

        self.message = ttk.Label(
            self.windw,
            text="Crée une grille pour commencer.",
            font=("Arial", 11)
        )

        self.message.pack(pady=5)

        cadre = ttk.Frame(self.windw)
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
            self.clic_cell
        )

    def creat_grill(self):

        try:

            lign = int(self.entree_lign.get())
            colon = int(self.entree_colon.get())

            if not (2 <= lign <= 60 and 2 <= colon <= 60):
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Erreur",
                "Entre des dimensions entières entre 2 et 60."
            )

            return

        self.lign = lign
        self.colon = colon

        self.grill = [
            [0 for _ in range(colon)]
            for _ in range(lign)
        ]

        self.a_posit = None
        self.z_posit = None
        self.wy = []

        self.drw_grill()

        self.message.config(
            text="grille créée. Choisis les outils pour dessiner."
        )

    def drw_grill(self):

        self.canvas.delete("all")

        tail = self.t_cell

        for ligne in range(self.lign):

            for colonne in range(self.colon):

                x1 = colonne * tail
                y1 = ligne * tail

                x2 = x1 + tail
                y2 = y1 + tail

                clr = "white"

                if self.grill[ligne][colonne] == 1:
                    clr = "black"

                if (ligne, colonne) in self.wy:
                    clr = "lightgreen"

                if (ligne, colonne) == self.a_posit:
                    clr = "dodgerblue"

                if (ligne, colonne) == self.z_posit:
                    clr = "tomato"

                self.canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill=clr,
                    outline="gray"
                )

        largeur = self.colon * tail
        hauteur = self.lign * tail

        self.canvas.configure(
            scrollregion=(0, 0, largeur, hauteur)
        )

    def clic_cell(self, event):

        if not self.grill:
            return

        x = self.canvas.canvasx(event.x)
        y = self.canvas.canvasy(event.y)

        colonne = int(x // self.t_cell)
        ligne = int(y // self.t_cell)

        if not (
            0 <= ligne < self.lign
            and 0 <= colonne < self.colon
        ):
            return

        posit = (ligne, colonne)

        mode = self.mode.get()

        if mode == "mur":

            self.grill[ligne][colonne] = 1

            if posit == self.a_posit:
                self.a_posit = None

            if posit == self.z_posit:
                self.z_posit = None

        elif mode == "pass":

            self.grill[ligne][colonne] = 0

        elif mode == "a_posit":

            if self.grill[ligne][colonne] == 1:
                self.message.config(
                    text="Le départ doit être sur un passage."
                )
                return

            self.a_posit = posit

        elif mode == "z_posit":

            if self.grill[ligne][colonne] == 1:
                self.message.config(
                    text="L'arrivée doit être sur un passage."
                )
                return

            self.z_posit = posit

        self.wy = []

        self.drw_grill()

        self.message.config(text="grille modifiée.")

    def ress(self):

        if not self.grill:
            messagebox.showwarning(
                "Attention",
                "Crée d'abord une grille."
            )
            return

        if self.a_posit is None or self.z_posit is None:
            messagebox.showwarning(
                "Attention",
                "Sélectionne un départ et une arrivée."
            )
            return

        dl, dc = self.a_posit
        al, ac = self.z_posit

        self.grill[dl][dc] = 0
        self.grill[al][ac] = 0

        resultat = fway(
            self.grill,
            self.a_posit,
            self.z_posit
        )

        self.wy = resultat if resultat is not None else []

        self.drw_grill()

        if resultat is None:

            self.message.config(
                text="Aucun chemin n'a été trouvé."
            )

        else:

            nombre_deplacements = len(resultat) - 1

            self.message.config(
                text=f"chemin trouvé ! {nombre_deplacements} déplacements."
            )


    def reinit(self):

        if not self.grill:
            return

        self.grill = [
            [0 for _ in range(self.colon)]
            for _ in range(self.lign)
        ]

        self.a_posit = None
        self.z_posit = None
        self.wy = []

        self.drw_grill()

        self.message.config(
            text="grille réinitialisée."
        )
