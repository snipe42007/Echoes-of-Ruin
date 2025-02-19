# ==================================================================
# === Création des templates pour le placement dans le code main ===
# ==================================================================

# ==============
# === IMPORT ===
# ==============
import pygame as pg
import random as rdm
import pandas as pd

from tile import Block

# ============================
# === DEFINITION DES CLASS ===
# ============================

class Cellule:
    def __init__(self, murNord, murEst, murSud, murOuest):
        self.murs={'N':murNord, 'E':murEst, 'S':murSud, 'O':murOuest}


class Labyrinthe:
    def __init__(self, hauteur, longueur):
        super().__init__()
        self.hauteur=hauteur
        self.longueur=longueur
        self.grille=self.construire_grille()

    def construire_grille(self):
        grille=[]
        for i in range(self.hauteur):
            ligne=[]
            for j in range(self.longueur):
                cellule=Cellule(True, True, True, True)
                ligne.append(cellule)
            grille.append(ligne)
        return grille

    def creer_passage(self, c1_lig, c1_col, c2_lig, c2_col):
        cellule1=self.grille[c1_lig][c1_col]
        cellule2=self.grille[c2_lig][c2_col]

        if c1_lig-c2_lig == 1 and c1_col == c2_col:
            cellule1.murs['N'] = False
            cellule2.murs['S'] = False

        elif c1_lig == c2_lig  and c1_col - c2_col == 1:
            cellule1.murs['O'] = False
            cellule2.murs['E'] = False

        elif c1_lig == c2_lig  and c1_col - c2_col == -1:
            cellule1.murs['E'] = False
            cellule2.murs['O'] = False

        elif c1_lig-c2_lig == -1 and c1_col == c2_col:
            cellule1.murs['S'] = False
            cellule2.murs['N'] = False

    def creer_porte_ligne_aleatoire(self, ligne, col1, col2):
        """
        crée une porte, aléatoirement, reliant ligne à ligne-1, située entre les colonnes col1 et col2

        """
        n=rdm.randint(col1, col2)
        self.creer_passage(ligne-1, n, ligne,n)

    def creer_porte_colonne_aleatoire(self, colonne, lig1, lig2):
        """
        crée une porte, aléatoirement, reliant colonne à colonne-1, située entre les lignes lig1 et lig2

        """
        n=rdm.randint(lig1, lig2)
        self.creer_passage(n, colonne-1, n, colonne)

    def creer_labyrinthe(self, ligne, colonne, haut, long):
        if haut == 1:
            for k in range(colonne, colonne+long-1):
                self.creer_passage(ligne, k, ligne, k+1)

        elif long == 1:
            for k in range(ligne, ligne+haut-1):
                self.creer_passage(k, colonne, k+1, colonne)

        else:
            n=0
            if haut == long:
                n=rdm.randint(1,2)
            if haut > long or n==1:
                coupe=rdm.randint(1, haut-1)
                self.creer_labyrinthe(ligne, colonne, coupe, long)
                self.creer_labyrinthe(ligne+coupe, colonne, haut-coupe, long)
                self.creer_porte_ligne_aleatoire(ligne+coupe, colonne, colonne+long-1)
            elif haut < long or n==2:
                coupe=rdm.randint(1, long-1)
                self.creer_labyrinthe(ligne, colonne, haut, coupe)
                self.creer_labyrinthe(ligne, colonne+coupe, haut, long-coupe)
                self.creer_porte_colonne_aleatoire(colonne+coupe, ligne, ligne+haut-1)


class Block(pg.sprite.Sprite):
    """ Représente chaque bloc de la map et des templates """
    def __init__(self, screen, x, y, img):
        super().__init__()
        self.screen = screen
        self.image = img
        self.rect = pg.Rect(x*32, y*32, 32, 32)
        self.position_in_template = (x, y)
        self.murs={'N':False, 'E':False, 'S':False, 'O':False}
    
    def update(self,movement):
        self.rect.x += round(movement[0])
        self.rect.y += round(movement[1])
    
    def __str__(self):
        return self.image, self.position_in_template, self.murs

    def __repr__(self):
        return 'Block'

class Template(pg.sprite.Sprite):
    """ Représente les templates placés sur la map """
    def __init__(self, x_start : int, y_start : int, size : tuple, content : list):
        super().__init__()
        self.x_origin = x_start
        self.y_origin = y_start
        self.size = size # Contient la largeur et la hauteur
        self.content = content
    
    def __str__(self):
        return 'Template'

    def __repr__(self):
        return self.content


# ================================
# === DEFINITION DES FONCTIONS ===
# ================================


def template_getter_from_csv(link:str):
    """Fonction récupérant un template dans le fichier .csv passer en paramètre, et en retourne sa version sous
        forme d'un tableau Numpy

    Args:
        link (str): lien vers le fichier .csv

    Returns:
        list : template sous forme de tableau python
    """
    data = (pd.read_csv(link)).values
    return data.tolist()

def get_random_list_of_templates(number_of_templates:int):
    
    templates_link_list = (pd.read_csv("../data/debug_templates/templates_files_name.csv")).values # liste des noms des fichiers contenant les templates
    n = len(templates_link_list)
    templates_list = []
    for i in range(number_of_templates): # rempli avec le nombre de templates voulu aléatoirement
        templates_list.append(template_getter_from_csv((templates_link_list[rdm.randint(0, n-1)])[0]))
    return templates_list

#print(len(template_getter_from_csv("data/debug_templates/empty_room-10x10.csv")[0]))
#print(get_random_list_of_templates(1))
