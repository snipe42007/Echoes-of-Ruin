# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg
from entity import Entity

# ========================
#      CLASSE BLOCK
# ========================


#  === Notes ===
# J'ai pris la liberte de rajouter 2 classes en plus des cellules:
#  - La classe Block qui est une cellule pleine
#  - La classe Ground qui est au contraire une cellule vide
# Je les ais ajoutee afin de nous faciliter la tache plus tard
# et pour que chaque classe puissent avoir leur propre contenue


class Block(pg.sprite.Sprite, Entity):
    """ Reprensente un objet plein qui ne peut etre traverse"""

    
    def __init__(self, x:int, y:int, 
                 width:int, height:int, image:pg.Surface, angle:int=0
                 ):
        super().__init__()
        self.image = pg.transform.rotate(image,angle)
        self.base_image = self.image
        self.rect = pg.Rect(x, y, width, height)
        self.pos = (x, y)

    
    # --- Getters ---
    def get_wall(self, arg:str):
        """ Renvoie "True" lorsque l'on demande le mur, car un block est forcement plein. """
        return True

    # === UPDATE ===
    def update(self, camera_gap:tuple[int,int]):
        self.rect.x = (self.pos[0] + camera_gap[0])*Entity.zoom
        self.rect.y = (self.pos[1] + camera_gap[1])*Entity.zoom

    # --- Surcharge d'operateur ---
    def __str__(self) -> str:
        return str(self.rect)

    def __repr__(self):
        return 'Block'



# ========================
#      CLASSE GROUND
# ========================

class Ground(pg.sprite.Sprite, Entity):
    """ Reprensente un sol vide qui peut etre traverse"""

    def __init__(self, x:int, y:int, width:int, height:int,
                  image:pg.Surface
                  ):
        super().__init__()
        self.image = image
        self.base_image = self.image
        self.rect = pg.Rect(x, y, width, height)
        self.pos = (x, y)

    # --- Getters ---
    def get_wall(self, arg:str):
        """ Renvoie "False" lorsque l'on demande le mur, car un sol est forcement vide. """
        return False

    # === UPDATE ===
    def update(self, camera_gap:tuple[int, int]):
        self.rect.x = (self.pos[0]  + camera_gap[0])*Entity.zoom
        self.rect.y = (self.pos[1]  + camera_gap[1])*Entity.zoom
    
    # --- Surcharge d'operateur ---
    def __str__(self):
        return str(self.rect)

    def __repr__(self):
        return 'Ground'


# ========================
#      CLASSE WALL
# ========================

class Wall(pg.sprite.Sprite, Entity):
    """ Represente une image de 32x32 representant un morceau du labyrinthe.

    Une cellule possede des murs compris entre 1 et 3 inclus"""

    
    def __init__(self, x:int, y:int, width:int, height:int, image:pg.Surface, angle:int,
                 N:bool=False,  E:bool=False, S:bool=False,O:bool=False
                 ):
        super().__init__()
        self.image = pg.transform.rotate(image,angle)
        self.base_image = self.image
        self.rect = pg.Rect(x, y, width, height)
        self.pos = (x, y)
        self.angle = angle
        self.walls={'N':N, 'E':E, 'S':S, 'O':O}
        if not angle == 0:
            self.rotate_walls()
    
    # --- Gestion Murs ---
    def rotate_walls(self):
        """ Tourne les murs en fonction de l'angle de rotation"""
        for i in range(self.angle//90):
            (self.walls["N"],self.walls["E"],
             self.walls["S"],self.walls["O"])=(self.walls["E"],self.walls["S"],
                                                self.walls["O"],self.walls["N"])
    

    # --- Getters ---
    def get_wall(self, string:str):
        """ Renvoie la valeur du mur demande"""
        return self.walls[string]
    
    def get_pos(self):
        return self.rect.x, self.rect.y

    # === UPDATE ===
    def update(self,camera_gap:tuple[int, int]):
        self.rect.x = (self.pos[0] + camera_gap[0])*Entity.zoom
        self.rect.y = (self.pos[1] + camera_gap[1])*Entity.zoom
    
    # --- Surcharge d'operateur ---
    def __str__(self) -> str:
        return str(self.rect)

    def __repr__(self):
        return 'Wall'
