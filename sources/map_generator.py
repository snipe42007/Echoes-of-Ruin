# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg
import random as rdm

from usefull_fonctions import image_loader
from tile import *


def map_generator(templates_list:list) -> list:
    """ Genere une carte avec les templates en fonction du nombre et de la taille des templates"""
    map = empty_map_generator(templates_list) # Genere une map vide
    add_templates_to_map( map, templates_list)   # Ajoute les templates a la map
    return map


def add_entities_to_groups(screen, map:list, tilegroup:pg.sprite.Group):
    """Ajoute des entitees dans les groupes en fonction des donnees de la map"""
    map_with_object =[]


    # --- Chargement des images ---
    RED_FLOOR_IMG = image_loader('assets/images/red_tile1.png')
    MAGENTA_FLOOR_IMG = image_loader('assets/images/magenta_tile1.png')

    # --- Debug (merci Luc)---
    TILE_0_SIDE_DEBUG = image_loader('assets/images/debug_tile/0_side_tile_debug.png')
    TILE_1_SIDE_DEBUG = image_loader('assets/images/debug_tile/1_side_tile_debug.png')
    TILE_2_SIDE_L_DEBUG = image_loader('assets/images/debug_tile/2_side_tile_L_debug.png')
    TILE_2_SIDE_PARAL_DEBUG = image_loader('assets/images/debug_tile/2_side_tile_paral_debug.png')
    TILE_3_SIDE_DEBUG = image_loader('assets/images/debug_tile/3_side_tile_debug.png')
    TILE_4_SIDE_DEBUG = image_loader('assets/images/debug_tile/4_side_tile_debug.png')
    TILE_ALERT_DEBUG = image_loader('assets/images/debug_tile/alert_tile_debug.png')

    # On parcours chaque elmt de la map
    for y in range(len(map)):
        new_row_for_map_object = []
        for x in range(len(map[0])) :
            elmt = map[y][x]
            var = None
            # Si l'elmt est un entier ET que son code et correct, on l'ajoute au group
            if type(elmt) is int :  # <- Check si elmt est un entier
                if elmt == 2:       # <- Check si le 2 correspond a son code 
                    # On ajoute le block au group
                    var = Block(screen, x*32, y*32, 32, 32, RED_FLOOR_IMG)

                elif elmt == 0:
                    var = Ground(screen, x*32, y*32, 32, 32, MAGENTA_FLOOR_IMG,0)

            
            # Si l'elmt est une str ET que son code et correct, on l'ajoute au group
            # On utilise une str pour transmettre + d'infos :
            # La premiere partie de la str contient le code de l'image,
            # La seconde est faite de trois chiffre et indique l'angle de rotation
            # 000 -> vers le haut, 090 -> vers la gauche, 180 -> vers le bas et 270 -> vers la droite
            # # L'ANGLE NE DOIT PAS ETRE NEGATIF !
            # Par convention, le premier mur est toujours en haut et les autres suivent dans le sens horaire
            
            elif type(elmt) is str :   # <- Verifie que c'est une str
                if elmt[:-3] == "0side":   # <- Verifie le code
                    var = Wall(screen, x*32, y*32, 32, 32, 
                                         TILE_0_SIDE_DEBUG, int(elmt[-3:]))
                    
                elif elmt[:-3] == "1side":
                    var = Wall(screen, x*32, y*32, 32, 32, 
                                         TILE_1_SIDE_DEBUG, int(elmt[-3:]),True)
                    
                elif elmt[:-3] == "2sideP":
                    var = Wall(screen, x*32, y*32, 32, 32, 
                                         TILE_2_SIDE_PARAL_DEBUG, int(elmt[-3:]),True, S=True)
                    
                elif elmt[:-3] == "2sideL":
                    var = Wall(screen, x*32, y*32, 32, 32, 
                                         TILE_2_SIDE_L_DEBUG, int(elmt[-3:]),True, True)
                    
                elif elmt[:-3] == "3side":
                    var = Wall(screen, x*32, y*32, 32, 32, 
                                         TILE_3_SIDE_DEBUG, int(elmt[-3:]),True, True, True)
               
            else:
                var = Block(screen, x*32, y*32, 32, 32, TILE_ALERT_DEBUG)# <- Block qui indique une erreur
            
            tilegroup.add(var) 
            new_row_for_map_object.append(var)
        # Des qu'on arrive au bout de la ligne, on vas au debut de la suivante
        map_with_object.append(new_row_for_map_object[:])
    return map_with_object


def verify_template_placement(map, template, x_start, y_start, x = 0, y = 0) -> bool:
    """Fonction recursive qui verifie que l'emplacement est libre durant la descente
     et qui place les valeurs du template lors de la remontee"""
    
    # Si il y a autre chose que du vide, on arrete
    if map[y_start + y][x_start + x] != 0:
        return False
    
    # Si on arrive a la fin : en renvoie True
    if (y == len(template)-1 and x == len(template[0])):
        return True
    
    # Si on arrive en fin de ligne, on change de ligne en revenant a la colone 0
    if x == len(template[0]):
        x = 0 
        y += 1
        booleen = verify_template_placement(map, template, x_start, y_start, x, y)
    # Sinon en verifie que le prochain emplacement de la ligne est libre
    else:
        booleen = verify_template_placement(map, template, x_start, y_start, x + 1, y)
    # Si tout est libre alors on place les elmt du template sur la map
    if booleen :
        map[y_start + y][x_start + x] = template[y][x]
    # Fait remonter le booleen qui indique l'echec ou la reussite du placement
    return booleen
        
        
def add_templates_to_map(map:list, templates_list:list):
    """Place les templates sur la map aléatoirement"""

    x, y = 0, 0 # x : colonne, y : ligne
    is_template_placed = False # Verifie que le template est placee
    iteration = 0  # Compte le nombre d'iteration dans la boucle while

    for template in templates_list:  # Place chaque template selon des coordonees random

        while not(is_template_placed) and iteration <= 15 : # 15 est totalement arbitraire
            x = rdm.randint(0, len(map) - len(template) - 3)       # Change les coordonees
            y = rdm.randint(0, len(map[0]) - len(template[0]) - 3)         
            is_template_placed = verify_template_placement(map, template, x, y) # Appele la fonction recursive 
            iteration += 1
               
            """
            Code pour expandre la map (inutile : cf. mon magnifique message sur discord)

            if iteration == 5 and not(is_template_placed):
                for row in map :
                    row += [0 for i in range(len(template[0]))]
                map += [[0 for i in range(len(map[0]))] for t in range(len(template))]
                print("done")
            """
        # Reset tout en vue d'un nouveau passage dans la boucle for
        is_template_placed = False
        iteration = 0


def empty_map_size_finder(template_list) -> tuple:
    """Détermine la taille de la map vide en fonction des templates à placer"""
    n = len(template_list)
    height, width = 0, 0
    if n < 3 :
        height, width = 10, 10   # Un peut de marge ne fait pas de mal ;-)
    
    for template in template_list:  # Aggrandit la map en fonction de la taille des templates
        height += len(template)
        width += len(template[0])
    return height, width


def empty_map_generator(template_list:list) -> list:
    # Génère la tilemap de hauteur height et de largeur width
    tuple_w_h = empty_map_size_finder(template_list)
    return [[0 for i in range(tuple_w_h[0])] for j in range(tuple_w_h[1])]# ==================================================================
# === Création des templates pour le placement dans le code main ===
# ==================================================================

# ==============
# === IMPORT ===
# ==============

import random as rdm
from block import Block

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


class Block_template:
    def __init__(self):
        self.murs={'N':False, 'E':False, 'S':False, 'O':False}
        self.image = '../assets/images/red_tile1.png'


class Template:
    def __init__(self, x_start : int, y_start : int, size : tuple, content : list):
        self.x_origin = x_start
        self.y_origin = y_start
        self.size = size # Contient la largeur et la hauteur
        self.content = content


# ===========================
# === DEFINITION FONCTION ===
# ===========================

def empty_template_generator(tuple_w_h:tuple):
    # Génère la tilemap de hauteur hight et de largeur width
    return [[Block_template for i in range(tuple_w_h[0])] for j in range(tuple_w_h[1])]


def template_generator():
    ''' Génère un template aléatoirement '''
    size = (rdm.randint(20), rdm.randint(20))
    template = empty_template_generator(size)
    return template
