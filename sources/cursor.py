# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg


class CellSelector(pg.sprite.Sprite):
    
    def __init__(self, blue_img, red_img, cell_pos:tuple):
        super().__init__()
        self.cell_pos = cell_pos # Position absolue
        self.zoom = 1 # Zoom
        self.rect = pg.rect.Rect(cell_pos, (32, 32))

        # Image
        self.base_blue_image = blue_img # Garde l'image rouge en memoire
        self.base_red_image = red_img # Garde l'image bleue en memoire
        self.base_image = blue_img # Image utilisee pour self.image
        self.image = blue_img   # Image affichee sur l'ecrant ( aggrandie)
        self.is_img_blue = True # Indique quelle est l'image actuelle
        self.alpha = 255


    # ================
    # === METHODES ===
    # ================

    # === ZOOM ===

    def zoom_img(self):
        """Permet de changer la taille des images lors d'un zoom"""
        self.image = pg.transform.scale(self.base_image, (32*self.zoom, 32*self.zoom))
        self.image.set_alpha(self.alpha)

    # === SETTERS ===

    def set_zoom(self, new_zoom:int):
        """Permet de changer le zoom du curseur"""
        self.zoom = new_zoom
        self.zoom_img()

    def set_alpha(self, value):
        """Permet de changer la transparence de l'image."""
        self.alpha = value
        self.image.set_alpha(value)


    # === DRAW ===

    def draw(self, Surface):
        Surface.blit(self.image, self.rect)


    # === UPDATE ===

    def update(self, camera_gap:tuple, mouse_cell:tuple, mob_cell_pos:tuple):

        # Update la position relative (px) du curseur
        self.rect.topleft = (
            (mouse_cell[0]*32 + camera_gap[0])*self.zoom,
            (mouse_cell[1]*32 + camera_gap[1])*self.zoom
            )
        
        # Update la position absolue du curseur
        self.cell_pos = mouse_cell
        

        # Permet de changer l'image si un mob est 'hover' ou non
        if self.is_img_blue :
            if self.cell_pos in mob_cell_pos :
                self.base_image = self.base_red_image
                self.zoom_img()
                self.is_img_blue = False
        else:
            if not self.cell_pos in mob_cell_pos :
                self.base_image = self.base_blue_image
                self.zoom_img()
                self.is_img_blue = True