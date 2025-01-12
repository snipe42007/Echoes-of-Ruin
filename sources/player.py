# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg

from pathfinder import aStar
from game_timer import Timer

class Player(pg.sprite.Sprite):
    def __init__(self, image, pos:tuple, size:tuple):
        super().__init__()
        self.image = image
        self.rect = pg.rect.Rect(pos[0], pos[1], size[0], size[1])
        self.pos = pos
        self.coord_cell = (pos[0]//32, pos[1]//32)
        self.path = []

        self.as_a_destination = False
        self.dx, self.dy = 0, 0

        # --- Movement Timer ---
        self.base_moving_time = 0.1
        self.timer = Timer(self.base_moving_time)


    def find_path(self, map, end_pos):
        var = aStar(map, self.coord_cell, end_pos)
        if var is not None :
            self.path = var[1:]
            self.as_a_destination = True
            self.timer.init()
        else:
            print("Vous ne pouvez pas aller là")

    def get_current_path(self):
        return self.path
    
    
    def update(self, camera_movements, camera_gap, deltatime):

        self.rect.x += camera_movements[0]
        self.rect.y += camera_movements[1]

        if self.as_a_destination :
            if len(self.path) > 0:
            
                if not self.timer.update(deltatime) :
                    if self.path[0][0] - self.coord_cell[0] != 0 :
                        self.dx += 32 / (
                            (self.path[0][0] - self.coord_cell[0]) * self.base_moving_time * 61
                            )
                    if self.path[0][1] - self.coord_cell[1] != 0 :
                        self.dy += 32 /(
                            (self.path[0][1] - self.coord_cell[1]) * self.base_moving_time * 61
                            )
                    self.rect.topleft = (
                        self.coord_cell[0]*32 + camera_gap[0] + self.dx,
                        self.coord_cell[1]*32 + camera_gap[1] + self.dy
                        )

                else:
                    self.dx, self.dy = 0, 0
                    self.coord_cell = self.path.pop(0)
                    self.rect.topleft = (
                        self.coord_cell[0]*32 + camera_gap[0],
                        self.coord_cell[1]*32 + camera_gap[1]
                        )
                    print(self.coord_cell)
                    self.timer.init()
                    
            else:
                self.as_a_destination = False
                self.timer.reset()
                print("Vous êtes arrivé")
        