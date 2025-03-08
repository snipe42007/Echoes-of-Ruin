# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg

from usefull_fonctions import scale_by


class Entity():
    
    # Variable de class
    # Permet de partager des variables entre TOUTES les instances de la class
    # Pour cela il faut faire <NomClass>.<variable> et non self.<variable>

    FPS = 60
    MAP = [[]]

    zoom = 1
    screen_ratio = (1,1)
    is_resize = False

    def __init__(self):

        self.base_image = pg.Surface((100,100))
        self.image = self.base_image
        self.rect = self.image.get_rect()
        

    def zoom_img(self):
        """Permet de changer la taille des images lors d'un zoom"""
        self.image = scale_by(self.base_image, Entity.zoom)

    def resize(self):
        """Permet de changer la taille des images lors d'un zoom"""
        self.image = scale_by(scale_by(self.base_image, Entity.screen_ratio), Entity.zoom)
        self.rect = self.image.get_rect(topleft=(self.rect.x*Entity.screen_ratio[0],
                                                 self.rect.y*Entity.screen_ratio[1]))
