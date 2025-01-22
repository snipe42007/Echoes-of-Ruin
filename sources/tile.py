# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg
import random as rd


# ========================
#      CLASSE BLOCK
# ========================


#  === Notes ===
# J'ai pris la liberte de rajouter 2 classes en plus des cellules:
#  - La classe Block qui est une cellule pleine
#  - La classe Ground qui est au contraire une cellule vide
# Je les ais ajoutee afin de nous faciliter la tache plus tard
# et pour que chaque classe puissent avoir leur propre contenue
# Par exemple, le sol peut avoir une image tournee aleatoirement
# pour eviter que les paternes des sols se repetent.


class Block(pg.sprite.Sprite):
    """ Reprensente un objet plein qui ne peut etre traverse"""
    # --- Init fonction ---
    def __init__(self, screen, x:int, y:int, 
                 width:int, height:int, image, angle:int=0):
        super().__init__()
        self.screen = screen
        self.image = pg.transform.rotate(image,angle)
        self.rect = pg.Rect(x, y, width, height)
        self.pos = (x, y)
    
    def get_wall(self, arg):
        """ Renvoie "True" lorsque l'on demande le mur, car un block est forcement plein. """
        return True

    def update(self,camera_gap):
        self.rect.x = self.pos[0] + camera_gap[0]
        self.rect.y = self.pos[1] + camera_gap[1]

    def __str__(self):
        return self.image

    def __repr__(self):
        return 'Block'


class Ground(pg.sprite.Sprite):
    """ Reprensente un sol vide qui peut etre traverse"""
    # --- Init fonction ---
    def __init__(self, screen, x:int, y:int, width:int, height:int,
                  image:pg.image, is_random_rotate_enable:bool=True):
        super().__init__()
        self.screen = screen
        self.image = image
        if is_random_rotate_enable:
            self.image = self.random_rotate(image)
        self.rect = pg.Rect(x, y, width, height)
        self.pos = (x, y)
    
    def random_rotate(self, img):
        """Renvoie une image tournee aleatoirement"""
        angle = 90* rd.randint(0,3)
        return pg.transform.rotate(img, angle)

    def get_wall(self, arg):
        """ Renvoie "False" lorsque l'on demande le mur, car un sol est forcement vide. """
        return False

    def update(self, camera_gap):
        self.rect.x = self.pos[0] + camera_gap[0]
        self.rect.y = self.pos[1] + camera_gap[1]
    
    def __str__(self):
        return self.image

    def __repr__(self):
        return 'Ground'



class Wall(pg.sprite.Sprite):
    """ Represente une image de 32x32 representant un morceau du labyrinthe.
        Une cellule possede des murs compris entre 1 et 3 inclus"""
    def __init__(self, screen, x:int, y:int, width:int, height:int, img, angle:int,
                 N:bool=False,  E:bool=False, S:bool=False,O:bool=False):
        
        super().__init__()
        self.screen = screen
        self.image = pg.transform.rotate(img,angle)
        self.rect = pg.Rect(x, y, width, height)
        self.pos = (x, y)
        self.angle = angle
        self.walls={'N':N, 'E':E, 'S':S, 'O':O}
        if not angle == 0:
            self.rotate_walls()
    
    def rotate_walls(self):
        """ Tourne les murs en fonction de l'angle de rotation"""
        for i in range(self.angle//90):
            (self.walls["N"],self.walls["E"],
             self.walls["S"],self.walls["O"])=(self.walls["E"],self.walls["S"],
                                                self.walls["O"],self.walls["N"])


    def get_wall(self, string:str):
        """ Renvoie la valeur du mur demande"""
        return self.walls[string]
    
    def get_pos(self):
        return self.rect.x, self.rect.y

    def update(self,camera_gap):
        self.rect.x = self.pos[0] + camera_gap[0]
        self.rect.y = self.pos[1] + camera_gap[1]
    
    def __str__(self):
        return self.image, self.walls

    def __repr__(self):
        return 'Wall'
