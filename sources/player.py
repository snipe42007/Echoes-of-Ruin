# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg

from pathfinder import aStar
from counter import Counter

class Player(pg.sprite.Sprite):
    def __init__(self, map, image, pos:tuple, size:tuple):
        super().__init__()
        self.image = image
        self.map = map
        self.rect = pg.rect.Rect(pos[0], pos[1], size[0], size[1])
        self.current_cell_pos = (pos[0]//32, pos[1]//32)
        self.previous_cell_pos = self.current_cell_pos
        
        # --- Pathfinder --- 
        self.path = []       # Chemin vers cible
        self.temp_path = []  # Nouveau chemin stocké temporairement. Rend l'animation fluide
        self.is_moving = False
        self.is_on_cell = True  # Verifie si le joueur est sur une celule ou entre 2
        self.dx, self.dy = 0, 0 # Correspond au decalage par frame pour l'animation de deplacements
        self.end_pos = self.current_cell_pos     # Garde en memoire la position a atteindre

        # --- Movement Timer ---
        self.base_moving_time = 0.3
        self.counter = Counter(self.base_moving_time)


    def find_path(self, mob_coordinates=[]):
        """Trouve le chemin le plus court entre la position du joueur et la cible"""

        var = aStar(self.map, self.current_cell_pos, self.end_pos, mob_coordinates)
        if var is not None : # Si le chemin existe
            self.path = var[1:]
            return len(self.path) > 0
        else:
            return False


    def get_current_path(self):
        """Retourne le chemin actuel du joueur"""
        return self.path


    def get_pos(self):
        """Retourne la position du joueur (en px)"""
        return self.rect.topleft

    def get_current_cell(self):
        """Retourne la position du joueur (en celules)"""
        return self.current_cell_pos
    
    def get_previous_cell(self):
        return self.previous_cell_pos
    

    def get_is_moving(self):
        """Indique si le joueur bouge vers une autre celule"""
        return self.is_moving


    def set_is_moving(self, booleen:bool):
        """Modifie la valeur du deplacement du joueur"""
        self.is_moving = booleen
    

    def set_end_pos(self, tuple:tuple):
        """Modifie la valeur de end_pos"""
        self.end_pos = tuple
    
    def update(self, deltatime, camera_gap, mob_coordinates):
        """Update la position du joueur"""
        turn = 0
        if self.is_moving:
            
            if self.is_on_cell : # S'il est deja sur une celule

                if self.find_path(mob_coordinates):  # S'il existe un chemin
                    self.previous_cell_pos = self.current_cell_pos
                    self.current_cell_pos = self.path.pop(0)
                    self.is_on_cell = False
                    self.dx, self.dy = 0, 0
                    self.counter.start()
                    turn += 1

                else : # S'il n'y a pas de chemin
                    self.is_moving = False
            else : # S'il n'est pas sur une celule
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
                    self.dx = 32 * (self.current_cell_pos[0] - self.previous_cell_pos[0])
                    self.dy = 32 * (self.current_cell_pos[1] - self.previous_cell_pos[1])
                    
                    


        # Update la position (px) du joueur
        self.rect.topleft = (
                        self.previous_cell_pos[0]*32 + camera_gap[0] + self.dx,
                        self.previous_cell_pos[1]*32 + camera_gap[1] + self.dy
                        )

        # Retourne le nombre de tours que doivent executer les mobs
        return turn
        