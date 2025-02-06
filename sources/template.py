# ==================================================================
# === Création des templates pour le placement dans le code main ===
# ==================================================================

# ==============
# === IMPORT ===
# ==============
import pygame as pg
import random as rdm
import pandas as pd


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
    def __init__(self, content : list):
        super().__init__()
        self.origin = None # x, y; coordonnée 0, 0 du template absolue dans la map
        self.size = self.__size_get(content) # Contient la largeur et la hauteur
        self.border = self.__get_border(content) # Liste des coordonnés des bordures 
        self.content = content # Contenue du template

    def __size_get(self, tab):
        """ Renvoie un tuple de la largeur et de la hauteur du template

        Args:
            tab (list): template

        Returns:
            tuple: hauteur et largeur du template
        """
        return self.__max_lenght_get(tab), len(tab)

    def __max_lenght_get(self, tab):
        """ Récupère la largeur maximal d'un template, au cas ou ce dernier soit de forme non carré 
            et donc prévoir suffisament d'espace pour son placement

        Args:
            tab (list): template

        Returns:
            int: largeur maximal du template
        """
        max_row_lenght = len(tab[0])
        for row in tab:
            for elt in row:
                current_row_lenght = 0
                if elt != "0":
                    current_row_lenght += 1
            if current_row_lenght > max_row_lenght:
                max_row_lenght = current_row_lenght
        return max_row_lenght
    
    def __get_border(self, content):
        """ Renvoie la liste des coordonnées relatives des blocs du template qui sont des bords

        Args:
            content (list): template

        Returns:
            list: liste de tuples des coordonnées des blocs du template qui sont des bords
        """
        list_border = []
        for row in range(self.size[1]):
            for column in range(self.size[0]):
                if (content[row][column] != '0' and # Si l'élément n'est pas 0
                        # Si l'on se trouve à la première ou dernière colonne
                        (column == 0 or column == self.size[0]-1 or 
                            # Si l'on se trouve à la première ou dernière ligne
                            row == 0 or row == self.size[1]-1)): 
                    list_border.append((column, row)) # Ajoute les coordonnées
                
                elif (content[row][column] != '0' and # Si l'élément n'est pas 0
                        # Si l'élément au dessus ou au dessus est 0
                        (content[row-1][column] == '0' or content[row+1][column] == '0' or 
                            # Si l'élément à droite ou à gauche est 0
                            content[row][column-1] == '0' or content[row][column+1] == '0')): 
                    list_border.append((column, row)) # Ajoute les coordonnées
        return list_border

    def __str__(self):
        return str(self.content)

    def __repr__(self):
        return 'Template'


# ================================
# === DEFINITION DES FONCTIONS ===
# ================================


def template_getter_from_csv(link:str):
    """Fonction récupérant un template dans le fichier .csv passer en paramètre, et en retourne sa version sous
        forme d'un tableau

    Args:
        link (str): lien vers le fichier .csv

    Returns:
        list : template sous forme de tableau python
    """
    return ((pd.read_csv(link)).values).tolist()

def get_random_list_of_templates(number_of_templates:int):
    # liste des noms des fichiers contenant les templates
    templates_link_list = (pd.read_csv("data/debug_templates/templates_files_name.csv")).values
    n = len(templates_link_list) # nombre de templates disponible
    templates_list = []
    for i in range(number_of_templates): # rempli avec le nombre de templates voulu aléatoirement
        templates_list.append(Template(template_getter_from_csv((templates_link_list[rdm.randint(0, n-1)])[0])))
    return templates_list

#data = Template(template_getter_from_csv("data/debug_templates/empty_L_room.csv"))
#print(data.border, len(data.border))

#print(get_random_list_of_templates(3)[0])