# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg
import random as rdm
# Importation des fichiers secondaires
from block import Block
from usefull_fonctions import *


# =================
# === FONCTIONS ===
# ================= 

# DISCLAIMER : Il faut garder la fonction dans le meme fichier que les images et les tilemaps
def block_placer(WIN, blockgroup, map:list, max_height_template:int,
                  min_distance_btwn_template:int = 1) -> pg.sprite.Group:
    """
    Permet de placer chaque block de la map en fonction des templates et de la map.
    """

    # === IMAGES ===
    RED_TILE_IMG = image_loader('assets/images/red_tile1.png')

    # === VARIABLES ===
    x_map=0 # colonne de la map
    y_map=0 # ligne de la map
    is_a_room_created = False # Indique si une pièce vient d'etre creee sur la ligne etudiee

    for row_map in map:
        for elmt in row_map :
            if type(elmt) is list :  # Regarde si l'elmt est une liste
                x_tilemap = 0 # colonne de la tilemap
                y_tilemap = 0 # ligne de la tilemap

                for row_elmt in elmt:
                    for var in row_elmt :
                        if var == 2:
                            blockgroup.add(Block(WIN, (x_map + x_tilemap)*32, 
                                                 (y_map + y_tilemap)*32,
                                                  32, 32, RED_TILE_IMG))
                        x_tilemap += 1
                    # Reset des variables en vue d'un autre passage dans la boucle
                    x_tilemap = 0
                    y_tilemap += 1
                
                x_map += len(elmt) + min_distance_btwn_template
                is_a_room_created = True
            x_map += 1

        if is_a_room_created: # Si une piece a ete creee lors du passage de la boucle, 
                              # on decale de la valeur de y
                              # Cela permet d eviter que les pieces se superposent
            y_map += max_height_template + min_distance_btwn_template
            is_a_room_created = False # Reset le booleen pour la prochaine ligne
        # Reset des variables en vue d'un autre passage dans la boucle
        x_map = 0
        y_map += 1


def map_constructor(width:int, height:int) -> list :
    """Genere une map de hauteur height et de largeur width"""
    return [[0 for i in range(width)] for j in range(height)]


def add_templates_to_map(map:list, templates_list:list) -> list:
    """Ajoute les templates aleatoirement dans la map sous forme de tableau en 2D"""
    while templates_list != [] :
        x = rdm.randint(0,len(map[0])-1)
        y = rdm.randint(0,len(map)-1)
        if map[y][x] == 0 : # Permet de verifier que l emplacement est bien libre
            map[y][x] = templates_list.pop(0) # Remplace l emplacement par le template qu on supprime 
    return map


# Appelle toutes les autres foctions pour generer une map
def map_generator(WIN, blockgroup, width:int, height:int, templates_list:list, 
                  max_height_template:int, min_distance_btwn_template:int = 1):
    """Genere une carte en fonction des dimentions, des templates et de leurs ecarts"""
    
    map = add_templates_to_map(map_constructor(width, height), templates_list)

    blockgroup = block_placer(WIN, blockgroup, map, max_height_template, min_distance_btwn_template)
    
    return map, blockgroup
