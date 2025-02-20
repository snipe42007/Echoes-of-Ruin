# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg

from counter import Counter
pg.font.init()


class TextHandler(pg.sprite.Sprite):
    """Permet d'afficher du text.
    
    font = Police du text
    
    size ( en px )
    
    movement = tuple qui indique le decalage du text chaque frame
    
    duration = duree de vie du text avant qu'il ne disparaisse
    
    antialias = Permet d'empecher que le text soit pixelise
    
    """
    zoom =1 # Indique le multiplicateur de taille/position

    def __init__(
            self, font:str, text:str, color, size:tuple, pos:tuple,
            movement:tuple=(0, 0), duration:int=None, antialias:bool=False
            ):
        super().__init__()

        # --- Font ---
        self.font = pg.font.SysFont(font,size[1])
        self.text = text
        self.size = size

        # --- Image ---
        self.image = self.font.render(text, antialias, color)
        self.zoom_img()

        # --- Rect/Position ---
        self.px_pos = (pos[0]*(32) + 16 - len(text)*size[0]//2, pos[1]*32)
        self.rect = pg.rect.Rect(self.px_pos, (len(text)*size[0],size[1]))
        self.movement = movement
        self.dx, self.dy = 0, 0

        # --- Duration ---
        if duration is not None :
            self.duration = duration
            self.counter = Counter(duration)
            self.counter.start()
    

    # ================
    # === METHODES ===
    # ================

    # --- Image ---
    def zoom_img(self):
        """Permet de changer la taille des images lors d'un zoom"""
        self.image = pg.transform.scale(
                self.image, 
                (len(self.text)*self.size[0]*TextHandler.zoom, 
                self.size[1]*TextHandler.zoom)
            )

    # === UPDATE ===
    def update(self, deltatime, camera_gap):
        if self.duration is not None :
            if self.counter.update(deltatime) :
                self.kill()

        self.dx += self.movement[0]
        self.dy += self.movement[1]

        self.rect.topleft = (
            (self.px_pos[0] + self.dx + camera_gap[0])*TextHandler.zoom,
            (self.px_pos[1] + self.dy + camera_gap[1])*TextHandler.zoom
        )