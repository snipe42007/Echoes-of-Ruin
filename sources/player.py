# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg

from pathfinder import aStar
from counter import Counter

class Player(pg.sprite.Sprite):
    def __init__(self, image, pos:tuple, size:tuple):
        super().__init__()
        self.image = image
        self.rect = pg.rect.Rect(pos[0], pos[1], size[0], size[1])
        self.coord_cell = (pos[0]//32, pos[1]//32)
        
        # --- Pathfinder --- 
        self.path = []       # Chemin vers cible
        self.temp_path = []  # Nouveau chemin stocké temporairement. Rend l'animation fluide
        self.is_moving = False
        self.is_on_cell = True  # Verifie si le joueur est sur une celule ou entre 2
        self.dx, self.dy = 0, 0 # Correspond au decalage par frame pour l'animation de deplacements

        # --- Movement Timer ---
        self.base_moving_time = 0.5
        self.counter = Counter(self.base_moving_time)


    def find_path(self, map, end_pos):
        """Trouve le chemin le plus court entre la position du joueur et la cible"""
        if self.path != []:
            var = aStar(map, self.path[0], end_pos)
        else:
            var = aStar(map, self.coord_cell, end_pos)

        if var is not None : # Si le chemin existe
            if self.path != []:
                self.temp_path = var
            else:
                self.path = var[1:]
                self.is_moving = True
                self.counter.init()
        else:
            print("Vous ne pouvez pas aller là")


    def get_current_path(self):
        """Retourne le chemin actuel du joueur"""
        return self.path


    def get_pos(self):
        """Retourne la position du joueur (en px)"""
        return self.rect.topleft

    def get_cell(self):
        """Retourne la position du joueur (en celules)"""
        return self.coord_cell

    def get_is_moving(self):
        """Indique si le joueur bouge vers une autre celule"""
        return self.is_moving


    def stop_moving(self):
        """Arrete le deplacement du joueur"""
        self.is_moving = False
    
    
    def update(self, deltatime, camera_gap):
        """Update la position du joueur"""
        turn = True
        if self.is_moving :
            if len(self.path) > 0:
            
                if not self.counter.update(deltatime) :
                    if self.path[0][0] - self.coord_cell[0] != 0 :
                        self.dx += 32 / (
                            (self.path[0][0] - self.coord_cell[0]) * self.base_moving_time * 60
                            )
                    if self.path[0][1] - self.coord_cell[1] != 0 :
                        self.dy += 32 /(
                            (self.path[0][1] - self.coord_cell[1]) * self.base_moving_time * 60
                            )

                elif self.temp_path != []:
                    self.dx, self.dy = 0, 0
                    self.path = self.temp_path
                    self.coord_cell = self.path.pop(0)
                    self.temp_path = []
                    self.counter.init()

                else:
                    self.dx, self.dy = 0, 0
                    self.coord_cell = self.path.pop(0)
                    self.is_on_cell = True
                    self.counter.init()

            else:
                self.is_moving = False
                self.dx, self.dy = 0, 0
                self.counter.reset()
                turn = False
        else : 
            self.dx, self.dy = 0, 0
            turn = False
        
        self.rect.topleft = (
                        self.coord_cell[0]*32 + camera_gap[0] + self.dx,
                        self.coord_cell[1]*32 + camera_gap[1] + self.dy
                        )
        return turn
        