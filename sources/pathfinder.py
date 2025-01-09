# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pgs

from queue import PriorityQueue


# =================
# === FONCTIONS ===
# =================

def h(cell1, cell2):
    """Heuristique : distance de Manhattan."""
    x1, y1 = cell1
    x2, y2 = cell2
    return abs(x1 - x2) + abs(y1 - y2)


def aStar(map, start, end):
    """Implémentation de l'algorithme A*."""
    # Initialisation des scores
    g_score = {(x,y): float('inf') for x in range(len(map[0])) for y in range(len(map))}
    g_score[start] = 0
    f_score = {(x,y): float('inf') for x in range(len(map[0])) for y in range(len(map))}
    f_score[start] = h(start, end)

    # File des priorités
    open_set = PriorityQueue()
    open_set.put((f_score[start], start))

    # Stockage des chemins
    came_from = {}
    # Direction des voisins
    neighbor_direction = {"N":"S", "S":"N", "E":"O", "O":"E"}

    while not open_set.empty():
        current = open_set.get()[1]

        # Si la destination est atteinte
        if current == end:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            path.reverse()
            return path

        # Vérification des voisins
        x, y = current
        for direction, (dx, dy) in {'N': (-1, 0), 'S': (1, 0), 'E': (0, 1), 'O': (0, -1)}.items():
            neighbor = (x + dx, y + dy)

            # Vérification des limites et des murs
            if (0 <= neighbor[0] < len(map[0]) and 0 <= neighbor[1] < len(map) and 
                not map[y][x].get_wall(direction) and not map[neighbor[1]][neighbor[0]].get_wall(neighbor_direction[direction])):

                temp_g_score = g_score[current] + 1

                # Si un meilleur chemin est trouvé
                if temp_g_score < g_score[neighbor]:
                    came_from[neighbor] = current
                    g_score[neighbor] = temp_g_score
                    f_score[neighbor] = temp_g_score + h(neighbor, end)
                    open_set.put((f_score[neighbor], neighbor))

    # Aucun chemin trouvé
    return None
