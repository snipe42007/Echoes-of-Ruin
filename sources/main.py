# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg
import random as rdm
# Importation des fichiers secondaires
from block import *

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


def add_entities_to_groups(map:list, tilegroup:pg.sprite.Group):
    """Ajoute des entitees dans les groupes en fonction des donnees de la map"""
    x=0 # colonne
    y=0 # ligne

    # On parcours chaque elmt de la map
    for row in map:
        for elmt in row :

            # Si l'elmt est un entier ET que son code et correct, on l'ajoute au group
            if type(elmt) is int :  # <- Check si elmt est un entier
                if elmt == 2:       # <- Check si le 2 correspond a son code 
                    # On ajoute le block au group
                    tilegroup.add(Ground(WIN, x*32, y*32, 32, 32, RED_FLOOR_IMG)) 

                elif elmt == 0:
                    tilegroup.add(Block(WIN, x*32, y*32, 32, 32, MAGENTA_FLOOR_IMG,0))


            # Si l'elmt est une str ET que son code et correct, on l'ajoute au group
            # On utilise une str pour transmettre + d'infos :
            # La premiere partie de la str contient le code de l'image,
            # La seconde est faite de trois chiffre et indique l'angle de rotation
            # 000 -> vers le haut, 090 -> vers la gauche, 180 -> vers le bas et 270 -> vers la droite
            # # L'ANGLE NE DOIT PAS ETRE NEGATIF !
            # Par convention, le premier mur est toujours en haut et les autres suivent dans le sens horaire
            
            elif type(elmt) is str :   # <- Verifie que c'est une str
                if elmt[:-3] == "0side":   # <- Verifie le code
                    tilegroup.add(Wall(WIN, x*32, y*32, 32, 32, 
                                         TILE_0_SIDE_DEBUG, int(elmt[-3:])))
                    
                elif elmt[:-3] == "1side":
                    tilegroup.add(Wall(WIN, x*32, y*32, 32, 32, 
                                         TILE_1_SIDE_DEBUG, int(elmt[-3:]),True))
                    
                elif elmt[:-3] == "2sideP":
                    tilegroup.add(Wall(WIN, x*32, y*32, 32, 32, 
                                         TILE_2_SIDE_PARAL_DEBUG, int(elmt[-3:]),True, S=True))
                    
                elif elmt[:-3] == "2sideL":
                    tilegroup.add(Wall(WIN, x*32, y*32, 32, 32, 
                                         TILE_2_SIDE_L_DEBUG, int(elmt[-3:]),True, True))
                    
                elif elmt[:-3] == "3side":
                    tilegroup.add(Wall(WIN, x*32, y*32, 32, 32, 
                                         TILE_3_SIDE_DEBUG, int(elmt[-3:]), True, True, True))
                
            else:
                tilegroup.add(Block(WIN, x*32, y*32, 32, 32, TILE_ALERT_DEBUG)) # <- Block qui indique une erreur
            
            x +=1 # Une fois que tout est verifie, on decale d'un cran sur la ligne
        # Des qu'on arrive au bout de la ligne, on vas au debut de la suivante
        x=0
        y+=1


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
    height, width = 5, 5   # Un peut de marge ne fait pas de mal ;-)
    
    for template in template_list:  # Aggrandit la map en fonction de la taille des templates
        height += len(template)
        width += len(template[0])
    return height, width


def empty_map_generator(tuple_w_h:tuple):
    # Génère la tilemap de hauteur height et de largeur width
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
tilegroup = pg.sprite.Group()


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
                  [[0,"3side090",0],["2sideL090","2sideL270",0],["2sideL180","2sideP000","3side000"]],
                  [[2,2,2,2],[2,0,0,2],[2,0,0,2],[2,2,2,2]],
                  [[0,2,2],[2,0,2],[2,2,0]],
                  [[2,2,2],[2,"0side000",2],[2,2,2]],
                  [[2,2,2],[0,0,0],[2,2,2]],
                  [[2,2,2,2],[2,0,0,2],[2,0,0,2],[2,2,2,2]],
                  [[2,2,2,2],[2,0,0,2],[2,0,0,2],[2,2,2,2]]
                  ]

    # === GENERE LA MAP ===
    map  = map_generator(templates_list) # Map principale
    add_entities_to_groups(map, tilegroup)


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
        tilegroup.update(block_movement)

        # === DRAW LES SPRITES === 
        tilegroup.draw(WIN)
        
        
        pg.display.update()    # Permet d'afficher les changements faits dans la boucle a l'ecrant
    
    pg.quit()   # Ferme la fenetre si la boucle while s'arrete 
main()
