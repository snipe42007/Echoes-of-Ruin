# =============================
# === Création des couloirs ===
# =============================


# ==============
# === IMPORT ===
# ==============

import pygame as pg
import random as rdm

from pathfinder import aStar


# ============================
# === DEFINITION DES CLASS ===
# ============================

class Corridor(pg.sprite.Sprite):
    """ Représente les couloirs entre les templates """
    def __init__(self, template_start, template_end):
        super().__init__()
        self.template_start = template_start
        self.template2_end = template_end
        self.succesive_position = self.found_succesive_position(template_start, template_end)
    
    def found_succesive_position(slef, template_start, template_end):
        return []


# ================================
# === DEFINITION DES FONCTIONS ===
# ================================

# === Fonctions pour calculer les distances entre tous les templates ===

def all_template_distance_founder(template_list):
    """ Renvoie une liste de tupple contenant les distances entre les templates

    Args:
        template_list (list): liste des templates placés sur la map

    Returns:
        list: liste de tupple étant de la forme (distance, template1, template2)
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
                                                (distance_caltulator_beetween_two_template(
                                                template_list[current_template_id],
                                                template_list[other_template_id],
                                                current_position), 
                                                                template_list[current_template_id],
                                                                        template_list[other_template_id]))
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
        int: distance entre deux templates
    """
    if template1_position[0] == 'left':

        if template1_position[1] == 'above':
            # Calcul de la différence entre les coordonnées des bords
            horizontal_soustraction = template2.origin[0] - (template1.origin[0] + template1.size[0])
            vertical_soustraction = template2.origin[1] - (template1.origin[1] + template1.size[1])
            
            # Si aucune des droites passant par les bords du template1 ne passe par template2
            if horizontal_soustraction >= 0 and vertical_soustraction >= 0:
                # On renvoi la distance de manathan entre les deux templates
                return horizontal_soustraction + vertical_soustraction
            else:
                # Sinon la distance entre deux qui n'est pas négative
                return max([horizontal_soustraction, vertical_soustraction])
        
        elif template1_position[1] == 'same':
            return template2.origin[0] - (template1.origin[0] + template1.size[0])
        
        else:
            # Calcul de la différence entre les coordonnées des bords
            horizontal_soustraction = template2.origin[0] - (template1.origin[0] + template1.size[0])
            vertical_soustraction = template1.origin[1] - (template2.origin[1] + template2.size[1])
            
            # Si aucune des droites passant par les bords du template1 ne passe par template2
            if horizontal_soustraction >= 0 and vertical_soustraction >= 0:
                # On renvoi la distance de manathan entre les deux templates
                return horizontal_soustraction + vertical_soustraction
            else:
                # Sinon la distance entre deux qui n'est pas négative
                return max([horizontal_soustraction, vertical_soustraction])
    
    
    elif template1_position[0] == 'right':
        
        if template1_position[1] == 'above':
            # Calcul de la différence entre les coordonnées des bords
            horizontal_soustraction = template1.origin[0] - (template2.origin[0] + template2.size[0])
            vertical_soustraction = template2.origin[1] - (template1.origin[1] + template1.size[1])
            
            # Si aucune des droites passant par les bords du template1 ne passe par template2
            if horizontal_soustraction >= 0 and vertical_soustraction >= 0:
                # On renvoi la distance de manathan entre les deux templates
                return horizontal_soustraction + vertical_soustraction
            else:
                # Sinon la distance entre deux qui n'est pas négative
                return max([horizontal_soustraction, vertical_soustraction])
        
        elif template1_position[1] == 'same':
            return template1.origin[0] - (template2.origin[0] + template2.size[0])
        
        else:
            # Calcul de la différence entre les coordonnées des bords
            horizontal_soustraction = template1.origin[0] - (template2.origin[0] + template2.size[0])
            vertical_soustraction = template1.origin[1] - (template2.origin[1] + template2.size[1])
            
            # Si aucune des droites passant par les bords du template1 ne passe par template2
            if horizontal_soustraction >= 0 and vertical_soustraction >= 0:
                # On renvoi la distance de manathan entre les deux templates
                return horizontal_soustraction + vertical_soustraction
            else:
                # Sinon la distance entre deux qui n'est pas négative
                return max([horizontal_soustraction, vertical_soustraction])
    
    
    elif template1_position[0] == 'same':
        
        if template1_position[1] == 'above':
            return template2.origin[1] - (template1.origin[1] + template1.size[1] - 1)
        
        else:
            return template1.origin[1] - (template2.origin[1] + template2.size[1] - 1)

def insertion_sort(list, elt):
    """ tri récusivement les distances entre les templates au moment de les ajouters à la liste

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