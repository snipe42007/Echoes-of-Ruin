# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Importation de toutes les bibliotheques
import pygame as pg
import random as rdm
from math import sqrt

from usefull_fonctions import image_loader
from tile import *
from corridor import *


# ================================
# === DEFINITION DES FONCTIONS ===
# ================================

# Génération de toute la map
def map_generator(templates_list:list, tilegroup:pg.sprite.Group, tile_style:str = 'stone', biome:str = 'basic') -> list:
    """ Genere une carte avec les templates en fonction du nombre et de la taille des templates"""

    # Création de la map
    map = empty_map_generator(templates_list) # Genere une map vide
    add_templates_to_map( map, templates_list) # Ajoute les templates a la map
    map = add_entities_to_groups(map, tilegroup, tile_style, biome) #Transforme str et int de la map en objet de type Ground et Wall
    
    # Ajout des couloirs
    corridor_list = create_all_corridor(map, templates_list) # Défini les couloirs qui vont être créés
    add_corridor_to_map(map, corridor_list, tilegroup, tile_style, biome) # Ajoute ces derniers à la map en objet de type Wall
    
    return map


# Ajout des blocs au groupe
def add_entities_to_groups(map:list, tilegroup:pg.sprite.Group, tile_style:str, biome:str):
    """Ajoute des entitees dans les groupes en fonction des donnees de la map"""
    map_with_object =[]
    

    # On parcours chaque elmt de la map
    for y in range(len(map)):
        new_row_for_map_object = []
        for x in range(len(map[0])) :
            elmt = map[y][x]
            var = Block(x*32, y*32, 32, 32, image_loader('../assets/images/debug/debug_tile/alert_tile_debug.png')) # <- Block qui indique une erreur
            # Si l'elmt est un entier ET que son code et correct, on l'ajoute au group
            if type(elmt) is int :  # <- Check si elmt est un entier
                var = Ground(x*32, y*32, 32, 32, image_loader('../assets/images/useful/ground_tile.png'))
                    
            
            # Si l'elmt est une str ET que son code et correct, on l'ajoute au group
            
            elif type(elmt) is str :# <- Verifie que c'est une str
                if elmt == '0': # Si le template n'est pas un carré
                    var = Ground(x*32, y*32, 32, 32, image_loader('../assets/images/useful/ground_tile.png'))
                else:
                    var = Wall( x*32, y*32, 32, 32, 
                                         image_loader(f'../assets/images/{biome}/{tile_style}/{tile_style}{elmt}.png'), N = elmt[0]=='w', E = elmt[1]=='w', 
                                                                                                                        S = elmt[2]=='w', O = elmt[3]=='w')
                    
            tilegroup.add(var) 
            new_row_for_map_object.append(var)
        # Des qu'on arrive au bout de la ligne, on vas au debut de la suivante
        map_with_object.append(new_row_for_map_object[:])
    return map_with_object

# === Ajout des couloirs entre les templates

def create_all_corridor(map, templates_list):
    
    # === Définition des variables === 
    corridor_list = [] # Liste des couloirs sous forme d'objet Corridr, utilisé pour les ajouter à la map plus tard
    template_graph = {} # Dictionnaire d'adjacences pour connaître les liens entre les templates
    template_distance_list = all_template_distance_founder(templates_list) # Liste des toutes les distances entre les templates
    all_templates_linked = False # booléen qui passe à vrai si tous les templates sont liées
    
    # Ajoutes les templates au dico d'adjacence
    for template in templates_list:
        template_graph[template] = []
    
    max_size_corridor = sqrt((len(map)**2 + len(map[0])**2)) // 7

    # === Boucle ===
    while not all_templates_linked:
        for information_of_2_templates in template_distance_list:
            
            if (template_graph[information_of_2_templates[1]] == [] or template_graph[information_of_2_templates[2]] == [] 
                        or information_of_2_templates[0] < max_size_corridor):
                
                template_distance_list.remove(information_of_2_templates) # Retire le tupple d'informations de la liste
                
                # Ajoute l'arc au dico d'adjacences
                template_graph[information_of_2_templates[1]].append(information_of_2_templates[2])
                template_graph[information_of_2_templates[2]].append(information_of_2_templates[1])
                
                # Ajoute le couloir à la liste des couloirs
                corridor_list.append(Corridor(map, information_of_2_templates))



        # for template, link in template_graph.items():
        #     if link == []:
                
        #         for information_of_2_templates in template_distance_list:
                    
        #             if template == information_of_2_templates[1]:
        #                 template_distance_list.remove(information_of_2_templates) # Retire le tupple d'informations de la liste
                        
        #                 # Ajoute l'arc au dico d'adjacences
        #                 template_graph[template].append(information_of_2_templates[2])
        #                 template_graph[information_of_2_templates[2]].append(template)
                        
        #                 # Ajoute le couloir à la liste des couloirs
        #                 corridor_list.append(Corridor(map, information_of_2_templates))
                    
        #             elif template == information_of_2_templates[2]:
        #                 template_distance_list.remove(information_of_2_templates) # Retire le tupple d'informations de la liste
                        
        #                 # Ajoute l'arc au dico d'adjacences
        #                 template_graph[template].append(information_of_2_templates[1])
        #                 template_graph[information_of_2_templates[1]].append(template)
                        
        #                 # Ajoute le couloir à la liste des couloirs
        #                 corridor_list.append(Corridor(map, information_of_2_templates))



        all_templates_linked = verify_all_template_linked(template_graph)
    
    return corridor_list
        

def verify_all_template_linked(template_graphe:dict):
    """ Fonction qui vérifie dans le dico d'adjacences des templates si ils sont tous liés

    Args:
        template_graphe (dict): dico d'adjacences

    Returns:
        bool: True s'ils sont tous liés, False sinon
    """
    print('nice')
    for elt in template_graphe.values():
        if elt == []:
            return False
    return True


def add_corridor_to_map(map, corridor_list, tilegroup, tile_style:str, biome:str):
    TILE_ALERT_DEBUG = image_loader('../assets/images/debug/debug_tile/alert_tile_debug.png')
    
    
    
    for corridor in corridor_list:
        
        open_template(map, corridor.corridor_absolute_pos_start_end_in_template[0], corridor.succesive_position[0])
        open_template(map, corridor.corridor_absolute_pos_start_end_in_template[1], corridor.succesive_position[-1])
        
        
        if not corridor.is_templates_near :
            
            for case in corridor.succesive_position:
                x, y = case[0], case[1]
                if not type(map[y][x]) == Wall:
                    var = Block(x*32, y*32, 32, 32, TILE_ALERT_DEBUG)
                tilegroup.add(var)
                map[y][x] = var
        
        else : # Casser les murs entre templates
            x1 = corridor.corridor_absolute_pos_start_end_in_template[0][0]
            y1 = corridor.corridor_absolute_pos_start_end_in_template[0][1]
            
            x2 = corridor.corridor_absolute_pos_start_end_in_template[1][0]
            y2 = corridor.corridor_absolute_pos_start_end_in_template[1][1]
            
            if corridor.distance_beetween_templates == 1:

                if x1 == x2:
                    x, y = x1, max([y1, y2]) - 1
                    var = Block(x*32, y*32, 32, 32, TILE_ALERT_DEBUG)
                
                elif y2 == y2:
                    x, y = max([x1, x2]) - 1, y1
                    var = Block(x*32, y*32, 32, 32, TILE_ALERT_DEBUG)
                
                tilegroup.add(var)
                map[y][x] = var
            
            else:
                
                if x1 == x2:
                    ...
                
                elif y1 == y2:
                    ...

        
def open_template(map, pos, next_pos):
    if pos[0]== next_pos[0]:
        ...





# === Ajout des templates ===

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
    is_template_placed = False # Verifie que le template est place
    iteration = 0  # Compte le nombre d'iteration dans la boucle while

    for template in templates_list:  # Place chaque template selon des coordonees random

        while not(is_template_placed) and iteration <= 150: # 15 est totalement arbitraire
            x = rdm.randint(0, len(map[0]) - template.size[0] - 3)       # Change les coordonees
            y = rdm.randint(0, len(map) - template.size[1] - 3)         
            is_template_placed = verify_template_placement(map, template.content, x, y) # Appele la fonction recursive 
            iteration += 1
            template.origin = (x, y) # set l'origine du template
        
        # Reset tout en vue d'un nouveau passage dans la boucle for
        is_template_placed = False
        iteration = 0


# === Génération de la map vide ===

def empty_map_size_finder(template_list) -> tuple:
    """Détermine la taille de la map vide en fonction des templates à placer"""
    n = len(template_list)
    height, width = 0, 0
    if n < 3 :
        height, width = 10, 10   # Un peut de marge ne fait pas de mal ;-)
    
    for template in template_list:  # Aggrandit la map en fonction de la taille des templates
        height += template.size[1]
        width += template.size[0]
    return height, width


def empty_map_generator(template_list:list) -> list:
    # Génère la tilemap de hauteur height et de largeur width
    tuple_w_h = empty_map_size_finder(template_list)
    return [[0 for i in range(tuple_w_h[0])] for j in range(tuple_w_h[1])]