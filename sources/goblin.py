# ======================
# === INITIALISATION ===
# ======================

import pygame as pg

from pathfinder import aStar
from counter import Counter


class Goblin(pg.sprite.Sprite):

    # Variable de class
    # Permet de partager des variables entre TOUTES les instances de la class
    # Pour cela il faut faire <NomClass>.<variable> et non self.<variable>
    # On peut modifier la variable en dehors de la class (ex: dans le main)
    FPS = 60
    MAP = None

    def __init__(self, image, pos, size):
        super().__init__()
        self.image = image
        self.rect = pg.rect.Rect(pos[0], pos[1], size[0], size[1])
        self.current_cell_pos = pos[0]//32, pos[1]//32
        self.previous_cell_pos = self.current_cell_pos

        # --- Pathfinder --- 
        self.path = []       # Chemin vers cible
        self.is_on_cell = True  # Verifie si le mob est sur une celule ou entre 2

        # --- Moving animation ---
        self.base_moving_time = 0.3
        self.counter = Counter(self.base_moving_time)
        self.dx, self.dy = 0, 0 # Correspond au decalage par frame pour l'animation de deplacements

        # --- Tours du mob ---
        self.turn = 0       # Indique le nbr de tours du mob

        # === STATS ===
        # --- Health ---
        self.health = 15   # La vie du mob
        self.is_alive = True # S'il est en vie
        # --- Movement speed ---
        self.movement_speed = 1     # Le nombre de tours utilises pour faire un deplacement
        # --- Attack ---
        self.attack = 5    # L'ataque du mob
        self.attack_range = 1  # Portee de l'ataque ( en celules )
        self.attack_speed = 1       # Le nombre de tours utilises pour faire une ataque

    def find_path(self, end_pos, mob_coordinates=[]) -> bool :
        """Trouve le chemin le plus court entre la position du goblin et la cible"""

        var = aStar(Goblin.MAP, self.current_cell_pos, end_pos, mob_coordinates)
        if var is not None : # Si le chemin existe
            self.path = var[1:-1]
            return len(self.path) > 0
        else:
            return False


    def get_current_path(self):
        """Retourne le chemin actuel du mob.
        Retourne la position du mob si le chemin est vide"""
        if self.path != []:
            return self.path
        return [self.current_cell_pos]
    

    def get_pos(self):
        """Retourne la position du mob (en px)"""
        return self.rect.topleft


    def get_current_cell(self):
        """Retourne la position du mob (en celules)"""
        return self.current_cell_pos


    def get_previous_cell(self):
        """Retourne la position precedente du mob (en celules)"""
        return self.previous_cell_pos


    def get_is_on_cell(self):
        """Indique si le mob bouge vers une autre celule"""
        return self.is_on_cell


    def stop_moving(self):
        """Arrete le deplacement du mob"""
        self.is_moving = False


    def take_damage(self, raw_damage):
        self.health -= raw_damage

    def get_health(self):
        return self.health
    
    def get_is_alive(self):
        return self.is_alive
    
    
    def update(self, deltatime, camera_gap, player_current_cell, turn, mob_coordinates):
        """Update le mob"""

        value_to_return = None
        damage_to_player = None
        self.turn += turn

        # SI LE MOB MEURT
        if self.health <= 0:
            self.is_alive = False
            return self.previous_cell_pos, self.kill()
        
        if self.is_on_cell : # S'il est sur une celule
            # Si le mob peut ataquer
            if (abs(player_current_cell[0] - self.current_cell_pos[0]) <= self.attack_range and
                abs(player_current_cell[1] - self.current_cell_pos[1]) <= self.attack_range and
                self.turn >= self.attack_speed
                ): # Si le joueur est a portee
                damage_to_player = self.attack
                self.turn -= self.attack_speed

            # S'il peut bouger
            elif (self.find_path(player_current_cell, mob_coordinates) and
                  self.turn >= self.movement_speed):  # S'il existe un chemin
                
                self.current_cell_pos = self.path.pop(0)
                value_to_return = self.previous_cell_pos
                self.is_on_cell = False
                self.counter.start()
                self.turn -= self.movement_speed
                    
                        
        else : # S'il n'est pas sur une celule
            if not self.counter.update(deltatime): # S'il est en train de bouger entre 2 celules

                if self.current_cell_pos[0] - self.previous_cell_pos[0] != 0 :
                    self.dx += 32 / (
                        (self.current_cell_pos[0] - self.previous_cell_pos[0]) *
                            self.base_moving_time * Goblin.FPS
                        )
                if self.current_cell_pos[1] - self.previous_cell_pos[1] != 0 :
                    self.dy += 32 / (
                        (self.current_cell_pos[1] - self.previous_cell_pos[1]) *
                            self.base_moving_time * Goblin.FPS
                        )
            else: # Lorsqu'il arrive sur une cellule
                self.is_on_cell = True
                self.dx, self.dy = 0, 0
                self.previous_cell_pos = self.current_cell_pos

        # Update la position (px) du mob
        self.rect.topleft = (
                        self.previous_cell_pos[0]*32 + camera_gap[0] + self.dx,
                        self.previous_cell_pos[1]*32 + camera_gap[1] + self.dy
                        )
        # Retourne la valeur de la celule precedente pour qu'elle soit suprimee de mob_coordinates
        return value_to_return, damage_to_player