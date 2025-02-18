# =============================
# === Création des couloirs ===
# =============================


# ==============
# === IMPORT ===
# ==============

import pygame as pg
import random as rdm

from pathfinder import aStar
from tile import Ground


# ============================
# === DEFINITION DES CLASS ===
# ============================

class Corridor(pg.sprite.Sprite):
    """ Représente les couloirs entre les templates """
    def __init__(self, map, information:tuple):
        super().__init__()
        self.__distance_beetween_templates__ = information[0]
        self.__template1__ = information[1]
        self.__template2__ = information[2]
        self.__template1_relative_pos__ = information[3]
        
        if self.__distance_beetween_templates__ < 0:
            self.__corridor_absolute_pos_start_end_in_template__ == self.__found_opening_beetween_two_templates__()
        
        else:    
            self.__corridor_absolute_pos_start_end_in_template__ = self.__start_end_absolute_pos_founder__()
            self.__corridor_absolute_pos_start_end_out_template__ = self.__start_end_aStar_pos_founder__(map)
            
            self.__succesive_position__ = self.__found_succesive_position__(map)
    
    def __start_end_absolute_pos_founder__(self): # a commenter
        """_summary_

        Returns:
            tupple: tupple de tupple, chacun contenant les coordonnées d'une des extrémités du couloir
        """
         
        # les x1, x2, y1, y2 sont les limites internes des templates, pour qu'il n'y est plus qu'a préciser la limite du template
        if self.__template1_relative_pos__[0] == 'left':
            
            if self.__template1_relative_pos__[1] == 'above':
                x1 = (self.__template1__.origin[0] + int((3 * self.__template1__.size[0]) / 4))
                y1 = (self.__template1__.origin[1] + int((3 * self.__template1__.size[1]) / 4))
                
                x2 = (self.__template2__.origin[0] + int(self.__template2__.size[0] / 4))
                y2 = (self.__template2__.origin[1] + int(self.__template2__.size[1] / 4))
            
                return (self.__random_choice_border__(self.__template1__, x1, self.__template1__.origin[0] + self.__template1__.size[0]
                                                                        , y1, self.__template1__.origin[1] + self.__template1__.size[1]),
                        self.__random_choice_border__(self.__template2__, x2, self.__template2__.origin[0]
                                                                        , y2, self.__template2__.origin[1]))
            
            
            elif self.__template1_relative_pos__[1] == 'under':
                x1 = (self.__template1__.origin[0] + int((3 * self.__template1__.size[0]) / 4))
                y1 = (self.__template1__.origin[1] + int(self.__template1__.size[1] / 4))
                
                x2 = (self.__template2__.origin[0] + int(self.__template2__.size[1] / 4))
                y2 = (self.__template2__.origin[1] + int((3 * self.__template2__.size[1]) / 4))
                
                return (self.__random_choice_border__(self.__template1__, x1, self.__template1__.origin[0] + self.__template1__.size[0]
                                                                        , y1, self.__template1__.origin[1]),
                        self.__random_choice_border__(self.__template2__, x2, self.__template2__.origin[0]
                                                                        , y2, self.__template2__.origin[1] + self.__template2__.size[1]))
            
            
            else: # a gauche au meme niveau
                x1 = (self.__template1__.origin[0] + self.__template1__.size[0])
                y1 = (self.__template2__.origin[1] + self.__template2__.size[1])
                
                x2 = (self.__template2__.origin[0])
                y2 = (self.__template1__.origin[1] + self.__template1__.size[1])
                
                return (self.__random_choice_border__(self.__template1__, x1, x1
                                                                        , y1, self.__template2__.origin[1]),
                        self.__random_choice_border__(self.__template2__, x2, x2
                                                                        , y2, self.__template1__.origin[1]))
                
        
        
        elif self.__template1_relative_pos__[0] == 'right':
            
            if self.__template1_relative_pos__[1] == 'above':
                x1 = (self.__template1__.origin[0] + int(self.__template1__.size[0] / 4))
                y1 = (self.__template1__.origin[1] + int((3 * self.__template1__.size[1]) / 4))
                
                x2 = self.__template2__.origin[0] + int((3 * self.__template2__.size[0]) / 4)
                y2 = self.__template2__.origin[1] + int(self.__template2__.size[1] / 4)
                
                return (self.__random_choice_border__(self.__template1__, x1, self.__template1__.origin[0]
                                                                        , y1, self.__template1__.origin[1] + self.__template1__.size[1]),
                        self.__random_choice_border__(self.__template2__, x2, self.__template2__.origin[0] + self.__template2__.size[0]
                                                                        , y2, self.__template2__.origin[1]))
            
            
            elif self.__template1_relative_pos__[1] == 'under':
                x1 = (self.__template1__.origin[0] + int(self.__template1__.size[0] / 4))
                y1 = (self.__template1__.origin[1] + int(self.__template1__.size[1] / 4))
                
                x2 = (self.__template2__.origin[0] + ((3 * self.__template2__.size[0]) / 4))
                y2 = (self.__template2__.origin[1] + ((3 * self.__template2__.size[1]) / 4))
                
                return (self.__random_choice_border__(self.__template1__, x1, self.__template1__.origin[0]
                                                                        , y1, self.__template1__.origin[1]),
                        self.__random_choice_border__(self.__template2__, x2, self.__template2__.origin[0] + self.__template2__.size[0]
                                                                        , y2, self.__template2__.origin[1] + self.__template2__.size[1]))
               
                
            else: # a droite au meme niveau
                x1 = (self.__template1__.origin[0])
                y1 = (self.__template2__.origin[1] + self.__template2__.size[1])
                
                x2 = (self.__template2__.origin[0] + self.__template2__.size[0])
                y2 = (self.__template1__.origin[1] + self.__template1__.size[1])
                
                return (self.__random_choice_border__(self.__template1__, x1, x1
                                                                        , y1, self.__template1__.origin[1]),
                        self.__random_choice_border__(self.__template2__, x2, x2
                                                                        , y2, self.__template2__.origin[1]))

        
        
        else:
            if self.__template1_relative_pos__[1] == 'above':
                x1 = (self.__template2__.origin[0] + self.__template2__.size[0])
                y1 = (self.__template1__.origin[1] + self.__template1__.size[1])
                
                x2 = (self.__template1__.origin[0] + self.__template1__.size[0])
                y2 = (self.__template2__.origin[1])
                
                return (self.__random_choice_border__(self.__template1__, x1, self.__template1__.origin[0]
                                                                        , y1, y1),
                        self.__random_choice_border__(self.__template2__, x2, self.__template2__.origin[0]
                                                                        , y2, y2))
                
            
            else: # under
                x1 = (self.__template2__.origin[0] + self.__template2__.size[0])
                y1 = (self.__template1__.origin[1])
                
                x2 = (self.__template1__.origin[0] + self.__template1__.size[0])
                y2 = (self.__template2__.origin[1] + self.__template2__.size[1])
                
                return (self.__random_choice_border__(self.__template1__, x1, self.__template1__.origin[0]
                                                                        , y1, y1),
                        self.__random_choice_border__(self.__template2__, x2, self.__template2__.origin[0]
                                                                        , y2, y2))

    def __random_choice_border__(self, template, x1 : int, x2 : int, y1 : int, y2 : int): # a commenter
        """_summary_

        Args:
            template (_type_): _description_
            x1 (int): _description_
            x2 (int): _description_
            y1 (int): _description_
            y2 (int): _description_

        Returns:
            _type_: _description_
        """
        x_min, x_max = min([x1, x2]), max([x1,x2])
        y_min, y_max = min([y1,y2]), max([y1,y2])
        
        possible_position = []
        for pos in template.border:            
            if x_min <= (pos[0] + template.origin[0]) <= x_max and y_min <= (pos[1] + template.origin[1]) <= y_max:
                possible_position.append((pos[0] + template.origin[0], (pos[1] + template.origin[1])))
        
        if possible_position == []:
            return self.__random_choice_border__(template, x_min-1, x_max+1, y_min-1, y_max+1)
        return rdm.choice(possible_position)

    def __start_end_aStar_pos_founder__(self, map): # a commenter
        # c ici que jai un probleme, je ne parvient pas a recuperer les types correctement, je recupere Ground meme lorsque je suis sur un mur Wall
        # Cette fonction vient recuperer les coordonnée du bloc adjacent (qui sera le debut du couloir en dehors du template) puisque les coo que jai deja recup sont celles dans le template
        pos_for_Astar = []
        pos = self.__corridor_absolute_pos_start_end_in_template__
        
        for i in range(2):
            current_template_pos = pos[i]
            
            print(type(map[current_template_pos[0]][current_template_pos[1]]))
            print(type(map[current_template_pos[0]][current_template_pos[1] - 1]))
            print(type(map[current_template_pos[0] + 1][current_template_pos[1]]))
            print(type(map[current_template_pos[0]][current_template_pos[1] + 1]))
            print(type(map[current_template_pos[0] - 1][current_template_pos[1]]))
            
            if type(map[current_template_pos[0]][current_template_pos[1] - 1]) == Ground: # au-dessus
                print(1)
                pos_for_Astar.append((current_template_pos[0], current_template_pos[1] - 1))
            
            elif type(map[current_template_pos[0] + 1][current_template_pos[1]]) == Ground: # à droite
                print(2)
                pos_for_Astar.append((current_template_pos[0] + 1, current_template_pos[1]))
            
            elif type(map[current_template_pos[0]][current_template_pos[1] + 1]) == Ground: # au-dessous
                print(3)
                pos_for_Astar.append((current_template_pos[0], current_template_pos[1] + 1))
            
            elif type(map[current_template_pos[0] - 1][current_template_pos[1]]) == Ground: # à gauche
                print(4)
                pos_for_Astar.append((current_template_pos[0] - 1, current_template_pos[1]))
        
        return tuple(pos_for_Astar)
            
    def __found_succesive_position__(self, map): # a commenter
        start_end = self.__corridor_absolute_pos_start_end_out_template__
        print(start_end)
        return aStar(map, start_end[0], start_end[1])
    
    def __found_opening_beetween_two_templates__(self):
        ...
    
    def __str__(self):
        return str(self.__corridor_absolute_pos_start_end_in_template__)
    
    def __repr__(self):
        return str(self.__corridor_absolute_pos_start_end_in_template__)


# ================================
# === DEFINITION DES FONCTIONS ===
# ================================

# === Fonctions pour calculer les distances entre tous les templates ===

def all_template_distance_founder(template_list):
    """ Renvoie une liste de tupple contenant les distances entre les templates

    Args:
        template_list (list): liste des templates placés sur la map

    Returns:
        list: liste de tupple étant de la forme (distance, template1, template2, position_template1)
    """
    all_template_distance_list = []
    
    for current_template_id in range(len(template_list)-1): # On parcours les id des templates jusqu'à l'avant dernier
        
        # On parcours les id des templates jusqu'au dernier et le current_template exclus
        for other_template_id in range(current_template_id + 1, len(template_list)):
            # On détermine position relative de l'origin du current_template par rapprort à l'autre
            current_position = (determine_horizontal_position_of_two_templates(template_list[current_template_id], 
                                                                                    template_list[other_template_id]),
                                determine_vertical_position_of_two_templates(template_list[current_template_id],
                                                                                    template_list[other_template_id]))
            
            # On ajoute à la liste des distances le tupple (distance, current_template, other_template) trié dans l'ordre croissant
            all_template_distance_list = insertion_sort(all_template_distance_list, 
                                                            distance_caltulator_beetween_two_template(
                                                                template_list[current_template_id],
                                                                template_list[other_template_id],
                                                                current_position))
    return all_template_distance_list


def determine_vertical_position_of_two_templates(current_template, other_template):
    """ Renvoie une chaîne de charactère présisant où se trouve le premier template
        verticalement par rapport à l'autre

    Args:
        current_template (Template): template de référence, c'est de lui dont on présisera la position par rapport à l'autre
        other_template (Template): deuxième template

    Returns:
        str: présice où se trouve le premier template par rapport à l'autre
    """
    if current_template.origin[1] < other_template.origin[1]: # S'il est en-dessous
        return 'above'
    elif current_template.origin[1] > other_template.origin[1]: # S'il est en-desous
        return 'under'
    else: # S'il est au même niveau
        return 'same'


def determine_horizontal_position_of_two_templates(current_template, other_template):
    """ Renvoie une chaîne de charactère présisant où se trouve le premier template
        horizontalement par rapport à l'autre

    Args:
        current_template (Template): template de référence, c'est de lui dont on présisera la position par rapport à l'autre
        other_template (Template): deuxième template

    Returns:
        str: présice où se trouve le premier template par rapport à l'autre
    """
    if current_template.origin[0] > other_template.origin[0]: # S'il est à droite
        return 'right'
    elif current_template.origin[0] < other_template.origin[0]: # S'il est à gauche
        return 'left'
    else: # S'il est au même niveau
        return 'same'


def distance_caltulator_beetween_two_template(template1, template2, template1_position):
    """ Renvoi la distance entre deux templates en fonction de leurs bords les plus proche

    Args:
        template1 (Template): template dont on dira la position
        template2 (Template): template de conparaison
        template1_position (tupple): position (horizontal, vertical) du template1 par rapport au template2

    Returns:
        tupple: tupple a ajouter a la liste des distance entre tous les templates de la forme
                (distance, template1, template2, position_template1)
    """
    if template1_position[0] == 'left':

        if template1_position[1] == 'above':
            # Calcul de la différence entre les coordonnées des bords
            horizontal_soustraction = template2.origin[0] - (template1.origin[0] + template1.size[0])
            vertical_soustraction = template2.origin[1] - (template1.origin[1] + template1.size[1])
            
            # Si aucune des droites passant par les bords du template1 ne passe par template2
            if horizontal_soustraction >= 0 and vertical_soustraction >= 0:
                # On renvoi la distance de manathan entre les deux templates
                return horizontal_soustraction + vertical_soustraction, template1, template2, template1_position
            else:
                # Sinon la distance entre deux qui n'est pas négative
                if horizontal_soustraction > vertical_soustraction:
                    return horizontal_soustraction, template1, template2, (template1_position[0], None)
                else:
                    return vertical_soustraction, template1, template2, (None, template1_position[1])
        
        elif template1_position[1] == 'same':
            return template2.origin[0] - (template1.origin[0] + template1.size[0]), template1, template2, template1_position
        
        else:
            # Calcul de la différence entre les coordonnées des bords
            horizontal_soustraction = template2.origin[0] - (template1.origin[0] + template1.size[0])
            vertical_soustraction = template1.origin[1] - (template2.origin[1] + template2.size[1])
            
            # Si aucune des droites passant par les bords du template1 ne passe par template2
            if horizontal_soustraction >= 0 and vertical_soustraction >= 0:
                # On renvoi la distance de manathan entre les deux templates
                return horizontal_soustraction + vertical_soustraction, template1, template2, template1_position
            else:
                # Sinon la distance entre deux qui n'est pas négative
                if horizontal_soustraction > vertical_soustraction:
                    return horizontal_soustraction, template1, template2, (template1_position[0], None)
                else:
                    return vertical_soustraction, template1, template2, (None, template1_position[1])
    
    
    elif template1_position[0] == 'right':
        
        if template1_position[1] == 'above':
            # Calcul de la différence entre les coordonnées des bords
            horizontal_soustraction = template1.origin[0] - (template2.origin[0] + template2.size[0])
            vertical_soustraction = template2.origin[1] - (template1.origin[1] + template1.size[1])
            
            # Si aucune des droites passant par les bords du template1 ne passe par template2
            if horizontal_soustraction >= 0 and vertical_soustraction >= 0:
                # On renvoi la distance de manathan entre les deux templates
                return horizontal_soustraction + vertical_soustraction, template1, template2, template1_position
            else:
                # Sinon la distance entre deux qui n'est pas négative
                if horizontal_soustraction > vertical_soustraction:
                    return horizontal_soustraction, template1, template2, (template1_position[0], None)
                else:
                    return vertical_soustraction, template1, template2, (None, template1_position[1])
        
        elif template1_position[1] == 'same':
            return template1.origin[0] - (template2.origin[0] + template2.size[0]), template1, template2, template1_position
        
        else:
            # Calcul de la différence entre les coordonnées des bords
            horizontal_soustraction = template1.origin[0] - (template2.origin[0] + template2.size[0])
            vertical_soustraction = template1.origin[1] - (template2.origin[1] + template2.size[1])
            
            # Si aucune des droites passant par les bords du template1 ne passe par template2
            if horizontal_soustraction >= 0 and vertical_soustraction >= 0:
                # On renvoi la distance de manathan entre les deux templates
                return horizontal_soustraction + vertical_soustraction, template1, template2, template1_position
            else:
                # Sinon la distance entre deux qui n'est pas négative
                if horizontal_soustraction > vertical_soustraction:
                    return horizontal_soustraction, template1, template2, (template1_position[0], None)
                else:
                    return vertical_soustraction, template1, template2, (None, template1_position[1])
    
    
    elif template1_position[0] == 'same':
        
        if template1_position[1] == 'above':
            return template2.origin[1] - (template1.origin[1] + template1.size[1] - 1), template1, template2, template1_position
        
        else:
            return template1.origin[1] - (template2.origin[1] + template2.size[1] - 1), template1, template2, template1_position


def insertion_sort(list, elt):
    """ Tri récusivement les distances entre les templates au moment de les ajouters à la liste

    Args:
        list (list): list des distances entre les templates
        elt (tupple): tupple distance, template1 et template2

    Returns:
        list: la liste contenant l'élément ajouter au bon endroit
    """
    if list == []:
        return [elt]
    elif list[0][0] >= elt[0]:
        return [elt] + list
    return list[:1] + insertion_sort(list[1:], elt)
