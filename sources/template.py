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


class Template(pg.sprite.Sprite):
    """Représente les templates placés sur la map"""

    def __init__(self, content: list):
        super().__init__()
        self.origin = None  # x, y; coordonnée 0, 0 du template absolue dans la map
        self.size = self.__size_get(content)  # Contient la largeur et la hauteur
        self.border = self.__get_border(content)  # Liste des coordonnés des bordures
        self.content = content  # Contenue du template

    def __size_get(self, tab):
        """Renvoie un tuple de la largeur et de la hauteur du template

        Args:
            tab (list): template

        Returns:
            tuple: hauteur et largeur du template
        """
        return self.__max_lenght_get(tab), len(tab)

    def __max_lenght_get(self, tab):
        """Récupère la largeur maximal d'un template, au cas ou ce dernier soit de forme non carré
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
        """Renvoie la liste des coordonnées relatives des blocs du template qui sont des bords

        Args:
            content (list): template

        Returns:
            list: liste de tuples des coordonnées des blocs du template qui sont des bords
        """
        list_border = []
        for row in range(self.size[1]):
            for column in range(self.size[0]):
                if (
                    content[row][column] != "0"  # Si l'élément n'est pas 0
                    and
                    # Si l'on se trouve à la première ou dernière colonne
                    (
                        column == 0
                        or column == self.size[0] - 1
                        or
                        # Si l'on se trouve à la première ou dernière ligne
                        row == 0
                        or row == self.size[1] - 1
                    )
                ):
                    list_border.append((column, row))  # Ajoute les coordonnées

                elif (
                    content[row][column] != "0"  # Si l'élément n'est pas 0
                    and
                    # Si l'élément au dessus ou au dessus est 0
                    (
                        content[row - 1][column] == "0"
                        or content[row + 1][column] == "0"
                        or
                        # Si l'élément à droite ou à gauche est 0
                        content[row][column - 1] == "0"
                        or content[row][column + 1] == "0"
                    )
                ):
                    list_border.append((column, row))  # Ajoute les coordonnées
        return list_border

    def __str__(self):
        return str(self.content)

    def __repr__(self):
        return "Template"


# ================================
# === DEFINITION DES FONCTIONS ===
# ================================


def template_getter_from_csv(link: str):
    """Fonction récupérant un template dans le fichier .csv passer en paramètre, et en retourne sa version sous
        forme d'un tableau

    Args:
        link (str): lien vers le fichier .csv

    Returns:
        list : template sous forme de tableau python
    """
    return ((pd.read_csv(link)).values).tolist()


def get_random_list_of_templates(number_of_templates: int):
    # liste des noms des fichiers contenant les templates
    templates_link_list = (
        pd.read_csv("sources/data/debug_templates/templates_files_name.csv")
    ).values
    n = len(templates_link_list)  # nombre de templates disponible
    templates_list = []
    for i in range(
        number_of_templates
    ):  # rempli avec le nombre de templates voulu aléatoirement
        templates_list.append(
            Template(
                template_getter_from_csv(
                    (templates_link_list[rdm.randint(0, n - 1)])[0]
                )
            )
        )
    return templates_list
