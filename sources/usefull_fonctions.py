# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg


# === FONCTIONS === 
def image_loader(path:str) -> pg.Surface:  
    """Permet d'importer des images"""
    return pg.image.load(path).convert_alpha()

def scale_by(image:pg.Surface, scale_rate):
    if type(scale_rate) is tuple or type(scale_rate) is list :
        return pg.transform.scale(image, (image.get_width()*scale_rate[0], image.get_height()*scale_rate[1]))
    else:
        return pg.transform.scale(image, (image.get_width()*scale_rate, image.get_height()*scale_rate))

def change_display(WIDTH, HEIGHT, is_window_fullscreen:bool):
    global screen
    if is_window_fullscreen :
        screen = pg.display.set_mode((WIDTH, HEIGHT-60), flags=pg.RESIZABLE, vsync=1)
    else :
        screen = pg.display.set_mode((WIDTH,HEIGHT),flags=pg.FULLSCREEN,vsync=1)