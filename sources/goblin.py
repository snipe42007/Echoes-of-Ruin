# ======================
# === INITIALISATION ===
# ======================

import pygame as pg

from pathfinder import aStar
from counter import Counter


class Goblin(pg.sprite.Sprite):
    def __init__(self, map, image, pos, size):
        super().__init__()
        self.image = image
        self.map = map
        self.rect = pg.rect.Rect(pos[0], pos[1], size[0], size[1])
        self.current_cell_pos = pos[0]//32, pos[1]//32
        self.previous_cell_pos = self.current_cell_pos


        # --- Pathfinder --- 
        self.path = []       # Chemin vers cible
        self.is_moving = False
        self.is_on_cell = True  # Verifie si le goblin est sur une celule ou entre 2
        self.dx, self.dy = 0, 0 # Correspond au decalage par frame pour l'animation de deplacements

        # --- Movement Timer ---
        self.base_moving_time = 0.3
        self.counter = Counter(self.base_moving_time)

        # --- Tours du goblin ---
        self.turn = 0       # Indique le nbr de tours du goblin


    def find_path(self, end_pos, mob_coordinates=[]) -> bool :
        """Trouve le chemin le plus court entre la position du goblin et la cible"""

        var = aStar(self.map, self.current_cell_pos, end_pos, mob_coordinates)
        if var is not None : # Si le chemin existe
            self.path = var[1:-1]
            return len(self.path) > 0
        else:
            return False


    def get_current_path(self):
        """Retourne le chemin actuel du goblin.
        Retourne la position du goblin si le chemin est vide"""
        if self.path != []:
            return self.path
        return [self.current_cell_pos]
    

    def get_pos(self):
        """Retourne la position du goblin (en px)"""
        return self.rect.topleft


    def get_current_cell(self):
        """Retourne la position du goblin (en celules)"""
        return self.current_cell_pos


    def get_previous_cell(self):
        """Retourne la position precedente du goblin (en celules)"""
        return self.previous_cell_pos


    def get_is_on_cell(self):
        """Indique si le goblin bouge vers une autre celule"""
        return self.is_on_cell


    def stop_moving(self):
        """Arrete le deplacement du goblin"""
        self.is_moving = False
    
    
    def update(self, deltatime, camera_gap, player_current_cell, player_previous_cell, turn, mob_coordinates):
        """Update le goblin"""
        value_to_return = None
        self.turn += turn
        if self.turn > 0 :
            if self.is_on_cell : # S'il est deja sur une celule
                if (
                        abs(player_current_cell[0] - self.previous_cell_pos[0]) <= 1 and
                        abs(player_current_cell[1] - self.previous_cell_pos[1]) <= 1
                        ):
                    print("hit")
                    self.turn -= 1
                    self.is_moving = False

                elif self.find_path(player_previous_cell, mob_coordinates):  # S'il existe un chemin
                    self.current_cell_pos = self.path.pop(0)
                    value_to_return = self.previous_cell_pos
                    self.is_on_cell = False
                    self.counter.start()

                else : # S'il n'y a pas de chemin
                    self.is_moving = False
                    
                        
            else : # if not self.is_on_cell :
                if not self.counter.update(deltatime): # S'il est en train de bouger entre 2 celules

                    if self.current_cell_pos[0] - self.previous_cell_pos[0] != 0 :
                        self.dx += 32 / (
                            (self.current_cell_pos[0] - self.previous_cell_pos[0])*self.base_moving_time*60
                            )
                    if self.current_cell_pos[1] - self.previous_cell_pos[1] != 0 :
                        self.dy += 32 / (
                            (self.current_cell_pos[1] - self.previous_cell_pos[1])*self.base_moving_time*60
                            )
                else: # Lorsqu'il arrive sur une cellule
                    self.is_on_cell = True
                    self.dx, self.dy = 0, 0
                    self.turn -= 1
                    self.previous_cell_pos = self.current_cell_pos
        # Update la position (px) du joueur
        self.rect.topleft = (
                        self.previous_cell_pos[0]*32 + camera_gap[0] + self.dx,
                        self.previous_cell_pos[1]*32 + camera_gap[1] + self.dy
                        )
        # Retourne la valeur de la celule precedente pour qu'elle soit suprimee de mob_coordinates
        return value_to_return
