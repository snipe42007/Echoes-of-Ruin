# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg
import random as rdm
# Importation des fichiers secondaires
from block import Block
import template as tmplt

# === INIT PYGAME ===
pg.init()
# Constantes
WIDTH,HEIGHT = 800,800  # Taille de la fenetre
# Creation de la fenetre
pg.display.set_caption("Rogue-like")
WIN = pg.display.set_mode((WIDTH,HEIGHT))


# === FONCTIONS === 
def image_loader(path):  # Permet d'importer des images
    return pg.image.load(path).convert_alpha()

def map_builder(tilemap):
    # Ajout des entitées dans les groupes
    x=0 # colonne
    y=0 # ligne
    for row in tilemap:
        for elmt in row :
            if elmt == 2:
                blockgroup.add(Block(WIN, x*32, y*32, 32, 32, METAL_FLOOR_IMG))
            elif elmt == 0:
                blockgroup.add(Block(WIN, x*32, y*32, 32, 32, BLACK_FLOOR_IMG))
            x +=1 
        x=0
        y+=1

def template_adder_to_map(template, x_constructor_start, y_constructor_start): 
    # Permet de placer le template déjà créer dans le map principal
    global map
    
    x = 0 #colonne
    y = 0 #ligne
    for row in template: # Récupère chaque ligne du template
        for elt in row: # Récupère chaque élément de la ligne du template
            if map[y_constructor_start + y][x_constructor_start + x] != 0:
                return ...
            map[y_constructor_start + y][x_constructor_start + x] = elt
            x += 1
        y += 1
        x = 0

def verify_template_placement(template, x_start, y_start, x = 0, y = 0):
    if map[y][x] != 0:
        return False
    if (y == len(template)-1 and x == len(template[y]-1)):
        return True
    if x == len(template[y])-1:
        x = -1
        y += 1
    if verify_template_placement(template, x_start, y_start, x+1, y):
        map[y_start + y][x_start + x] = template[y][x]
    return False
        
        
        
def template_placeur(templates_list):
    # Place les templates sur la map aléatoirement
    
    # Variables
    x, y = 0, 0 # x : colonne, y : ligne
    x_lim, y_lim = 0, 0 # x : colonne, y : ligne
    
    for template in templates_list:
        # if x > x_lim + 4 :
        #     x_lim = x
        # if y > y_lim + 4 :
        #     y_lim = y
        
        # x_distance_entre_template, y_distance_entre_template =  rdm.randint(2, 5), rdm.randint(2, 5)
        # x, y = x_lim + x_distance_entre_template, y_lim + y_distance_entre_template
        # template_adder_to_map(template, x, y)
        # if x_lim < x_lim + x_distance_entre_template + len(template[0]):
        #     x_lim += len(template[0]) + x_distance_entre_template
        # if y_lim < y_lim + y_distance_entre_template + len(template):
        #     y_lim += len(template) + y_distance_entre_template
        
        x, y = rdm.randint(0, len(map[0]) - len(template[0]) - 3), rdm.randint(0, len(map) - len(template) - 3)
        verify_template_placement(template, x, y)
        
        
def map_size_finder(template_list):
    #Détermine la taille de la map en fonction des templates à placer
    hight, width = 0, 0
    
    for template in template_list:
        hight += len(template) + 1
        width += len(template[0]) + 1
    
    return hight, width

def tilemap_constructor(hight, width):
    # Génère la tilemap de hauteur hight et de largeur width
    return [[0 for i in range(width)] for j in range(hight)]

# === VARIABLES ET CONSTANTES ===

# Chargement des images
METAL_FLOOR_IMG = image_loader('assets/images/red_tile1.png')
BLACK_FLOOR_IMG = image_loader('assets/images/black_tile1.png')

# Variables
# Map principale
map = None

# Listes des templates
templates_list = [[[2,2,2],[2,0,2],[2,2,2]],
                  [[2,2,2],[2,0,2],[2,2,2]],
                  [[2,2,2],[2,0,2],[2,2,2]],
                  [[2,2,2],[2,0,2],[2,2,2]]
                  ]

# =====================
# === SPRITE GROUPS ===
# =====================
blockgroup = pg.sprite.Group()

# =========================
# === BOUCLE PRINCIPALE ===
# =========================
def main():
    global map
    hight_size_map, width_size_map = map_size_finder(templates_list)
    map = tilemap_constructor(hight_size_map, width_size_map)
    
    template_placeur(templates_list)
    run = True   # Booleen permetant au jeu de tourner
    
    map_builder(map)
    
    while run :   # <-- Tant que run == True, le jeu continue de tourner
        for event in pg.event.get():
            if event.type == pg.QUIT :
                run = False
        
        
        blockgroup.draw(WIN)
        
        
        pg.display.update()    # Permet d'afficher les changements faits dans la boucle a l'ecrant
    
    pg.quit()   # Ferme la fenetre si la boucle while s'arrete 
main()