# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg


class CellSelector(pg.sprite.Sprite):
    
    def __init__(self, img, size, pos):
        super().__init__()
        self.image = img
        self.size = size
        self.pos = pos
        self.rect = pg.rect.Rect(pos, size)
