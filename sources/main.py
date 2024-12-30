# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg
import random as rdm
# Importation des fichiers secondaires
from block import Block

# === INIT PYGAME ===
pg.init()
# Constantes
WIDTH,HEIGHT = 800,800  # Taille de la fenetre
# Creation de la fenetre
pg.display.set_caption("Rogue-like")
WIN = pg.display.set_mode((WIDTH,HEIGHT))

# === FONCTIONS === 
def image_loader(path) -> pg.image:  
    """Permet d'importer des images"""
    return pg.image.load(path).convert_alpha()


def draw_bg(color="black"):
    """Remplie la fenetre de la couleur choisie.
    Prend des mots clees ou un tuple (R,G,B)"""
    WIN.fill(color)


def map_generator(templates_list:list) -> list:
    """ Genere une carte avec les templates en fonction du nombre et de la taille des templates"""
    map = empty_map_generator(empty_map_size_finder(templates_list))  # Genere une map vide
    add_templates_to_map(map, templates_list)   # Ajoute les templates a la map
    return map



def add_entities_to_groups(map:list, blockgroup:pg.sprite.Group):
    """Ajout des entitées dans les groupes en fonction de la map"""
    x=0 # colonne
    y=0 # ligne

    # On parcours chaque elmt de la map
    for row in map:
        for elmt in row :

            # Si l'elmt est un entier ET que son code et correct, on l'ajoute au group
            if type(elmt) is int :  # <- Check si elmt est un entier
                if elmt == 2:       # <- Le 2 correspond a son code 
                    # On ajoute le block au group
                    blockgroup.add(Block(WIN, x*32, y*32, 32, 32, RED_FLOOR_IMG)) 

                elif elmt == 0:
                    blockgroup.add(Block(WIN, x*32, y*32, 32, 32, MAGENTA_FLOOR_IMG))
            
            # Si l'elmt est une str ET que son code et correct, on l'ajoute au group
            # On utilise une str pour transmettre + d'infos :
            # La premiere partie de la str contient le code de l'image,
            # La seconde est faite de trois chiffre et indique l'angle de rotation
            # 000 -> vers le haut, 090 -> vers la gauche, 180 -> vers le bas et 270 -> vers la droite
            # PS : on peut aussi utiliser les signes "+" et "-" devant 90
            elif type(elmt) is str :   
                if elmt[:-3] == "0side": 
                    blockgroup.add(Block(WIN, x*32, y*32, 32, 32, 
                                         pg.transform.rotate(TILE_0_SIDE_DEBUG,float(elmt[-3:]))))
                elif elmt[:-3] == "1side":
                    blockgroup.add(Block(WIN, x*32, y*32, 32, 32, 
                                         pg.transform.rotate(TILE_1_SIDE_DEBUG,float(elmt[-3:]))))
            else:
                blockgroup.add(Block(WIN, x*32, y*32, 32, 32, TILE_ALERT_DEBUG))
            x +=1 
        x=0
        y+=1


def verify_template_placement(map, template, x_start, y_start, x = 0, y = 0) -> bool:
    """Fonction recursive qui verifie que l'emplacement est libre durant la descente
     et qui place les valeurs du template lors de la remontee"""
    if map[y_start + y][x_start + x] != 0:
        return False
    if (y == len(template)-1 and x == len(template[0])):
        return True
    if x == len(template[0]):
        x = 0 
        y += 1
        booleen = verify_template_placement(map, template, x_start, y_start, x, y)
    else:
        booleen = verify_template_placement(map, template, x_start, y_start, x + 1, y)
    if booleen :
        map[y_start + y][x_start + x] = template[y][x]
    return booleen
        
        
def add_templates_to_map(map:list, templates_list:list):
    """Place les templates sur la map aléatoirement"""

    x, y = 0, 0 # x : colonne, y : ligne
    is_template_placed = False # Verifie que le template est placee
    iteration = 0  # Compte le nombre d'iteration dans la boucle while

    for template in templates_list:  # Place chaque template selon des coordonees random

        while not(is_template_placed) and iteration <= 15 : 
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

        is_template_placed = False
        iteration = 0


def empty_map_size_finder(template_list) -> tuple:
    """Détermine la taille de la map vide en fonction des templates à placer"""
    height, width = 0, 0
    
    for template in template_list:  # Aggrandit la map en fonction de la taille des templates
        height += len(template)
        width += len(template[0])
    return height, width


def empty_map_generator(tuple_w_h:tuple):
    # Génère la tilemap de hauteur hight et de largeur width
    return [[0 for i in range(tuple_w_h[0])] for j in range(tuple_w_h[1])]


# === VARIABLES ET CONSTANTES ===

# --- Constantes ---
FPS = 60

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


# =====================
# === SPRITE GROUPS ===
# =====================
blockgroup = pg.sprite.Group()


# =========================
# === BOUCLE PRINCIPALE ===
# =========================
def main():


    # =====================
    # === PRELIMINAIRES ===
    # =====================
    
    run = True   # Booleen permetant au jeu de tourner
    clock = pg.time.Clock()  # Permet de limiter le framerate
   
    # Listes des templates
    templates_list = [
                  [[2,0,2],[2,0,2],[2,0,2]],
                  [[0,2,2],[2,0,2],[2,2,0]],
                  [[2,2,2],[2,0,2],[2,2,2]],
                  [[2,2,2],[0,"1side180",0],[2,2,2]],
                  [[2,2,2,2],[2,0,0,2],[2,0,0,2],[2,2,2,2]],
                  [[0,2,2],[2,0,2],[2,2,0]],
                  [[2,2,2],[2,"0side000",2],[2,2,2]],
                  [[2,2,2],[0,0,0],[2,2,2]],
                  [[2,2,2,2],[2,0,0,2],[2,0,0,2],[2,2,2,2]],
                  [[2,2,2,2],[2,0,0,2],[2,0,0,2],[2,2,2,2]]
                  ]

    # === GENERE LA MAP ===
    map  = map_generator(templates_list) # Map principale
    add_entities_to_groups(map, blockgroup)


    # =========================
    # === BOUCLE PRINCIPALE ===
    # =========================
    while run :   # <-- Tant que run est vrai, le jeu continue de tourner

        draw_bg()
        # === CLOCK ET DELTATIME ===
        deltatime = clock.tick(FPS) * 0.001  # Garantit un deplacement en pixel/sec constant

        # === EVENTS ===
        for event in pg.event.get(): # Recupere tous les event chaque frame
            if event.type == pg.QUIT : # Permet de fermet la fenetre
                run = False

            # --- CAMERA LIBRE (DEV) ---
            # Permet de se deplacer en camera libre sur la map 
            # Ce n est qu une illusion car on decale en realite tous les elmt vers la direction inverse
            camera_speed = 300 * deltatime  # Vitesse de la camera en pixel/sec (300px/sec)
            block_movement = [0,0]
            key_pressed = pg.key.get_pressed()  # Recupere les touches pressees
            if key_pressed[pg.K_z] : # Ce qui entre crochet est la touche demandee, le tout est un booleen
                block_movement[1] += camera_speed
            if key_pressed[pg.K_s] :
                block_movement[1] -= camera_speed
            if key_pressed[pg.K_q]:
                block_movement[0] += camera_speed
            if key_pressed[pg.K_d] :
                block_movement[0] -= camera_speed
        
        # === UPDATE LES SPRITES ===
        blockgroup.update(block_movement)

        # === DRAW LES SPRITES === 
        blockgroup.draw(WIN)
        
        
        pg.display.update()    # Permet d'afficher les changements faits dans la boucle a l'ecrant
    
    pg.quit()   # Ferme la fenetre si la boucle while s'arrete 
main()
