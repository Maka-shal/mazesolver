
from collections import deque


def fway(grille, a_posit, z_posit):

    if not grille or not grille[0]:
        raise ValueError("La grille est vide.")

    lign = len(grille)
    colon = len(grille[0])

    if any(len(ligne) != colon for ligne in grille):
        raise ValueError("La grille doit être rectangulaire.")

    def is_vald(posit):

        ligne, colonne = posit

        return (
            0 <= ligne < lign
            and 0 <= colonne < colon
        )

    def is_pass(posit):

        ligne, colonne = posit

        return grille[ligne][colonne] in (0, "0")

    if not is_vald(a_posit):
        raise ValueError("Départ invalide.")

    if not is_vald(z_posit):
        raise ValueError("Arrivée invalide.")

    if not is_pass(a_posit):
        raise ValueError("Le départ est sur un mur.")

    if not is_pass(z_posit):
        raise ValueError("L'arrivée est sur un mur.")


    file = deque([a_posit])

    visit = {a_posit}

    prdcess = {
        a_posit: None
    }

    directions = [(-1, 0),(1, 0),(0, -1),(0, 1)]

    while file:

        posit = file.popleft()

        if posit == z_posit:
            break

        ligne, colonne = posit

        for dl, dc in directions:

            v = (
                ligne + dl,
                colonne + dc
            )

            if (
                is_vald(v)
                and v not in visit
                and is_pass(v)
            ):

                visit.add(v)

                prdcess[v] = posit

                file.append(v)


    if z_posit not in prdcess:
        return None


    wy = []

    posit = z_posit

    while posit is not None:

        wy.append(posit)

        posit = prdcess[posit]

    wy.reverse()

    return wy
