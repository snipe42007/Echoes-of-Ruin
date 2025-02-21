# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg
import random as rdm

from usefull_fonctions import image_loader
from tile import *
from corridor import *


# ================================
# === DEFINITION DES FONCTIONS ===
# ================================

# Génération de toute la map
def map_generator(templates_list:list, tilegroup:pg.sprite.Group) -> list:
    """ Genere une carte avec les templates en fonction du nombre et de la taille des templates"""

    # Création de la map
    map = empty_map_generator(templates_list) # Genere une map vide
    add_templates_to_map( map, templates_list) # Ajoute les templates a la map
    map = add_entities_to_groups(map, tilegroup)
    
    # Ajout des couloirs
    list_corridor = create_all_corridor(map, templates_list)
    add_corridor_to_map(map, list_corridor, tilegroup)
    
    #add_all_corridor_to_map(map, templates_list) # Ajoute les couloirs a la map
    
    
    return map

# Ajout des blocs au groupe
def add_entities_to_groups(map:list, tilegroup:pg.sprite.Group):
    """Ajoute des entitees dans les groupes en fonction des donnees de la map"""
    map_with_object =[]


    # --- Chargement des images ---
    RED_FLOOR_IMG = image_loader('../assets/images/red_tile1.png')
    MAGENTA_FLOOR_IMG = image_loader('../assets/images/magenta_tile1.png')

    # --- Debug (merci Luc)---
    TILE_0_SIDE_DEBUG = image_loader('../assets/images/debug_tile/0_side_tile_debug.png')
    TILE_1_SIDE_DEBUG = image_loader('../assets/images/debug_tile/1_side_tile_debug.png')
    TILE_2_SIDE_L_DEBUG = image_loader('../assets/images/debug_tile/2_side_tile_L_debug.png')
    TILE_2_SIDE_PARAL_DEBUG = image_loader('../assets/images/debug_tile/2_side_tile_paral_debug.png')
    TILE_3_SIDE_DEBUG = image_loader('../assets/images/debug_tile/3_side_tile_debug.png')
    TILE_4_SIDE_DEBUG = image_loader('../assets/images/debug_tile/4_side_tile_debug.png')
    TILE_ALERT_DEBUG = image_loader('../assets/images/debug_tile/alert_tile_debug.png')

    # On parcours chaque elmt de la map
    for y in range(len(map)):
        new_row_for_map_object = []
        for x in range(len(map[0])) :
            elmt = map[y][x]
            var = Block(x*32, y*32, 32, 32, TILE_ALERT_DEBUG)# <- Block qui indique une erreur
            # Si l'elmt est un entier ET que son code et correct, on l'ajoute au group
            if type(elmt) is int :  # <- Check si elmt est un entier
                if elmt == 2:       # <- Check si le 2 correspond a son code 
                    # On ajoute le block au group
                    var = Block(x*32, y*32, 32, 32, RED_FLOOR_IMG)

                elif elmt == 0:
                        var = Ground(x*32, y*32, 32, 32, MAGENTA_FLOOR_IMG)
                    
            
            # Si l'elmt est une str ET que son code et correct, on l'ajoute au group
            # On utilise une str pour transmettre + d'infos :
            # La premiere partie de la str contient le code de l'image,
            # La seconde est faite de trois chiffre et indique l'angle de rotation
            # 000 -> vers le haut, 090 -> vers la gauche, 180 -> vers le bas et 270 -> vers la droite
            # # L'ANGLE NE DOIT PAS ETRE NEGATIF !
            # Par convention, le premier mur est toujours en haut et les autres suivent dans le sens horaire
            
            elif type(elmt) is str :# <- Verifie que c'est une str
                if elmt == "0":
                    var = Ground(x*32, y*32, 32, 32, MAGENTA_FLOOR_IMG) # Un peu shlag !!!!!!!
                    
                elif elmt[:-3] == "0side":   # <- Verifie le code
                    var = Wall(x*32, y*32, 32, 32, 
                                         TILE_0_SIDE_DEBUG, int(elmt[-3:]))
                    
                elif elmt[:-3] == "1side":
                    var = Wall(x*32, y*32, 32, 32, 
                                         TILE_1_SIDE_DEBUG, int(elmt[-3:]),N=True)
                    
                elif elmt[:-3] == "2sideP":
                    var = Wall(x*32, y*32, 32, 32, 
                                         TILE_2_SIDE_PARAL_DEBUG, int(elmt[-3:]),N=True, E=False, S=True)

                elif elmt[:-3] == "2sideL":
                    var = Wall(x*32, y*32, 32, 32, 
                                         TILE_2_SIDE_L_DEBUG, int(elmt[-3:]),N=True, E=True)

                elif elmt[:-3] == "3side":
                    var = Wall( x*32, y*32, 32, 32, 
                                         TILE_3_SIDE_DEBUG, int(elmt[-3:]),N=True, E=True, S=True)
                elif elmt[:-3] == "4side":
                    var = Wall( x*32, y*32, 32, 32, 
                                         TILE_4_SIDE_DEBUG, int(elmt[-3:]),N=True, E=True, S=True, O=True)
                    
            tilegroup.add(var) 
            new_row_for_map_object.append(var)
        # Des qu'on arrive au bout de la ligne, on vas au debut de la suivante
        map_with_object.append(new_row_for_map_object[:])
    return map_with_object

# === Ajout des couloirs entre les templates

def create_all_corridor(map, templates_list):
    corridor_list = []
    templates_linked_dico = {}
    template_distance_list = all_template_distance_founder(templates_list)
    number_of_corridor = len(templates_list)
    all_template_linked = False
    i = 0
    
    while not all_template_linked:
        distance_and_two_template = template_distance_list.pop(0)
        
        corridor_list.append(Corridor(map, distance_and_two_template))
        
        i += 1 
        if i == 5:
            all_template_linked = True
    
    return corridor_list
        
        


def add_corridor_to_map(map, corridor_list, tilegroup):
    TILE_ALERT_DEBUG = image_loader('../assets/images/debug_tile/alert_tile_debug.png')
    
    
    
    for corridor in corridor_list:
        if corridor.is_templates_near :
            for case in corridor.succesive_position:
                x, y = case[0], case[1]
                if not type(map[y][x]) == Wall:
                    var = Block(x*32, y*32, 32, 32, TILE_ALERT_DEBUG)
                    tilegroup.add(var)
                    map[y][x] = var
        else : # Casser les murs entre templates
            pass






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