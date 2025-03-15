# Echoes of Ruin
# Rhein, Corbeil, Magnaudeix, Godin
# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg


from text_handler import Text
from button import Button

# === FONCTIONS ===
def image_loader(path: str) -> pg.Surface:
    """Permet d'importer des images"""
    return pg.image.load(path).convert_alpha()


def scale_by(image: pg.Surface, scale_rate):
    if type(scale_rate) is tuple or type(scale_rate) is list:
        return pg.transform.scale(
            image,
            (image.get_width() * scale_rate[0], image.get_height() * scale_rate[1]),
        )
    else:
        return pg.transform.scale(
            image, (image.get_width() * scale_rate, image.get_height() * scale_rate)
        )


def change_display(WIDTH, HEIGHT, is_window_fullscreen: bool):
    global screen
    if is_window_fullscreen:
        screen = pg.display.set_mode((WIDTH, HEIGHT - 60), flags=pg.RESIZABLE, vsync=1)
    else:
        screen = pg.display.set_mode((WIDTH, HEIGHT), flags=pg.FULLSCREEN, vsync=1)


def get_signed_number(value):
    if value > 0:
        return "+" + str(value)
    elif value < 0:
        return str(value)
    else:
        return "0"


stats_name = {
    "health": " - Santé : ",
    "max_health": " - Santé max : ",
    "defense": " - Defense : ",
    "penetration": " - Penetration : ",
    "movement_time": " - Temps de deplacement : ",
    "attack": " - Attaque : ",
    "attack_range": " - Portée d'attaque : ",
    "attack_speed": " - Interval d'attaque : ",
    "dodge_chance": " - Esquive :",
    "precision": " - Precision : ",
    "block_chance": " - Chance de bloquer :",
    "vision": " - Vision : ",
}


def get_stat_display_name(key):
    return stats_name[key]

def create_button(*text):
    list_button = []
    print(text)
    for txt in text:
        print(txt)
        list_button.append(Button(100, 400, (400, 100),
                                Text(
                                "arial", txt, (0,0,0), (40,40), (100, 50)
                                )
                                , (100,100,100)
                                )
                           )
    return list_button

def scaled_background(width, height):
    """ Renvoie l'image de fond du menu mise à l'échelle de la fenêtre

    Args:
        width (int): largeur de l'écran
        height (int): heuteur de l'écran

    Returns:
        pygame_surface_Surface: image de fond redimmensionnée
    """
    background = image_loader('sources/assets/images/background/castle.png')
    return pg.transform.scale(background, (width, height))
    