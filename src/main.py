
import tkinter as tk

from grafic_interfac import MazeSolver


def main():

    windw = tk.Tk()

    application = MazeSolver(windw)

    windw.mainloop()


if __name__ == "__main__":
    main()
