
import tkinter as tk

from grafic_interfac import MazeSolver


def main():

    fenetre = tk.Tk()

    application = MazeSolver(fenetre)

    fenetre.mainloop()


if __name__ == "__main__":
    main()
