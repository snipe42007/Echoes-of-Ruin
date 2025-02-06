# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg

from pathfinder import aStar
from counter import Counter

class Player(pg.sprite.Sprite):
    
    # Variable de class
    # Permet de partager des variables entre TOUTES les instances de la class
    # Pour cela il faut faire <NomClass>.<variable> et non self.<variable>
    FPS = 60
    MAP = None

    def __init__(self, image, pos:tuple, size:tuple):
        super().__init__()
        # === Init ===
        self.image = pg.transform.scale(image, (32, 32))
        self.rect = pg.rect.Rect(pos[0], pos[1], size[0], size[1])
        self.current_cell_pos = (pos[0]//32, pos[1]//32)
        self.previous_cell_pos = self.current_cell_pos
        
        # === Pathfinder === 
        self.path = []       # Chemin vers cible
        self.temp_path = []  # Nouveau chemin stocké temporairement. Rend l'animation fluide
        self.is_moving = False  # Indique si le joueur bouge
        self.is_on_cell = True  # Verifie si le joueur est sur une celule ou entre 2
       
        self.end_pos = self.current_cell_pos     # Garde en memoire la position a atteindre

        # === Moving animation ===
        self.base_moving_time = 0.3  # En seconde
        self.counter = Counter(self.base_moving_time)
        self.dx, self.dy = 0, 0 # Correspond au decalage par frame pour l'animation de deplacements

        # === STATS ===
        # --- Health ---
        self.health = 20   # La vie du mob
        # --- Movement speed ---
        self.movement_speed = 1     # Le nombre de tours utilises pour faire un deplacement
        # --- Attack ---
        self.attack = 5    # L'ataque du mob
        self.attack_range = 2
        self.attack_speed = 0.5       # Le nombre de tours utilises pour faire une ataque
        self.is_attacking = False
    
    
    # =================
    # === FONCTIONS ===
    # =================

    # === PATHFINDER ET DEPLACEMENT ===

    def find_path(self, mob_coordinates=[]):
        """Trouve le chemin le plus court entre la position du joueur et la cible"""
        var = aStar(Player.MAP, self.current_cell_pos, self.end_pos, mob_coordinates)
        if var is not None : # Si le chemin existe
            self.path = var[1:]
            return len(self.path) > 0
        else:
            return False

    # --- Getters ---
    def get_current_path(self):
        """Retourne le chemin actuel du joueur"""
        return self.path

    def get_pos(self):
        """Retourne la position du joueur (en px)"""
        return self.rect.topleft

    def get_current_cell(self):
        """Retourne la position du joueur (en celules)"""
        return self.current_cell_pos
    
    def get_is_moving(self):
        """Indique si le joueur bouge vers une autre celule"""
        return self.is_moving

    # --- Setters ---
    def set_is_moving(self, booleen:bool):
        """Modifie la valeur du deplacement du joueur"""
        self.is_moving = booleen
    
    def set_end_pos(self, tuple:tuple):
        """Modifie la valeur de end_pos"""
        self.end_pos = tuple


    # === INTERACTION ENTRE ENTITES ===

    def get_raw_attack(self):
        return self.attack
    
    def get_range(self):
        return self.attack_range
    
    def attack_a_mob(self, mob_pos):
        """Fait l'action d'ataquer.

        Retourne None si n'est pas a portee
        """
        if (
            abs(self.current_cell_pos[0] - mob_pos[0]) <= self.attack_range and
            abs(self.current_cell_pos[1] - mob_pos[1]) <= self.attack_range
            ):
            self.is_attacking = True
            self.is_moving = False
            return self.attack
        return None
    
    def take_damage(self, raw_damage):
        """Aplique les degats brute"""
        self.health -= raw_damage
        self.is_moving = False
    


    # === UPDATE ===

    def update(self, deltatime, camera_gap, mob_coordinates):
        """Update la position du joueur"""

        turn = 0 # Indique le nombre de tours qu'auront les mobs

        #  SI LE JOUEUR MEURT 
        if self.health <= 0:
            self.kill()

        # SI LE JOUEUR EST SUR UNE CELULE
        if self.is_on_cell :

            #  SI LE JOUEUR SE DEPLACE 
            if self.is_moving: # Si le joueur se deplace

                if self.find_path(mob_coordinates):  # S'il existe un chemin
                    self.previous_cell_pos = self.current_cell_pos
                    self.current_cell_pos = self.path.pop(0)
                    self.is_on_cell = False
                    self.dx, self.dy = 0, 0
                    self.counter.start()
                    turn += self.movement_speed

                else : # S'il n'y a pas de chemin
                    self.is_moving = False

                # SI LE JOUEUR ATAQUE 
            if self.is_attacking :
                self.is_attacking = False
                turn += self.attack_speed

        # SI LE JOUEUR EST ENTRE 2 CELULES
        else : 
            if not self.counter.update(deltatime): # S'il est en train de bouger entre 2 celules

                    if self.current_cell_pos[0] - self.previous_cell_pos[0] != 0 :
                        self.dx += 32 / (
                            (self.current_cell_pos[0] - self.previous_cell_pos[0]) *
                             self.base_moving_time * Player.FPS
                            )
                    if self.current_cell_pos[1] - self.previous_cell_pos[1] != 0 :
                        self.dy += 32 / (
                            (self.current_cell_pos[1] - self.previous_cell_pos[1]) * 
                             self.base_moving_time * Player.FPS
                            )


            else: # Lorsqu'il arrive sur une cellule
                self.is_on_cell = True
                self.dx = 32 * (self.current_cell_pos[0] - self.previous_cell_pos[0])
                self.dy = 32 * (self.current_cell_pos[1] - self.previous_cell_pos[1])

        # Update la position (px) du joueur
        self.rect.topleft = (
                        self.previous_cell_pos[0]*32 + camera_gap[0] + self.dx,
                        self.previous_cell_pos[1]*32 + camera_gap[1] + self.dy
                        )

        # Retourne le nombre de tours que doivent executer les mobs
        return turn
        