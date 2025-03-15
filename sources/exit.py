# Echoes of Ruin
# Rhein, Corbeil, Magnaudeix, Godin
# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg

from entity import Entity

class Exit(Entity, pg.sprite.Sprite):
    
    def __init__(self, image, cell_pos):
        Entity.__init__(self, image, cell_pos)
        pg.sprite.Sprite.__init__(self)
        self.cell_pos = cell_pos
        
    def update(self, camera_gap, player_pos, mode):
        
        Entity.update(self, camera_gap)

        
        if self.cell_pos == player_pos :
            return "generate_level"
        return mode