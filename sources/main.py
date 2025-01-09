# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg
import random as rdm
# Importation des fichiers secondaires
from tile import *
from map_generator import map_generator, add_entities_to_groups
from pathfinder import aStar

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



# === VARIABLES ET CONSTANTES ===

# --- Constantes ---
FPS = 60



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
    map = map_generator(templates_list) # Map principale
    map = add_entities_to_groups(WIN, map, tilegroup)

    # !!! === DEBUGAGE === !!!
    # Init le start du pathfinder
    path_start = (0,0)

    # =========================
    # === BOUCLE PRINCIPALE ===
    # =========================
    while run :   # <-- Tant que run est vrai, le jeu continue de tourner

        draw_bg()
        # === CLOCK ET DELTATIME ===
        deltatime = clock.tick(FPS) * 0.001  # Garantit un deplacement en pixel/sec constant
        mouse_pos_x, mouse_pos_y = pg.mouse.get_pos()       # Recupere la position de la sourie
        key_pressed = pg.key.get_pressed()   # Recupere les touches pressees

        # === EVENTS ===
        for event in pg.event.get(): # Recupere tous les event chaque frame
            if event.type == pg.QUIT : # Permet de fermet la fenetre
                run = False

            # !!! === DEBUGAGE === !!!
            # Set le nouveau point de depart du pathfinder lors d'un clic sourie
            if event.type == pg.MOUSEBUTTONDOWN :  
                path_start = (mouse_pos_x//32, mouse_pos_y//32)
            

            # --- CAMERA LIBRE (DEV) ---
            # Permet de se deplacer en camera libre sur la map 
            # Ce n est qu une illusion car on decale en realite tous les elmt vers la direction inverse
            camera_speed = 300 * deltatime  # Vitesse de la camera en pixel/sec (300px/sec)
            block_movement = [0,0]
              
            if key_pressed[pg.K_z] : # Ce qui entre crochet est la touche demandee, le tout est un booleen
                block_movement[1] += camera_speed
            if key_pressed[pg.K_s] :
                block_movement[1] -= camera_speed
            if key_pressed[pg.K_q]:
                block_movement[0] += camera_speed
            if key_pressed[pg.K_d] :
                block_movement[0] -= camera_speed
        

            if key_pressed[pg.K_r]:
                path_start = None
        
        # === UPDATE LES SPRITES ===
        tilegroup.update(block_movement)

        # === DRAW LES SPRITES === 
        tilegroup.draw(WIN)



        # !!! === DEBUGAGE === !!!
        # Affiche les points du pathfinder
        point_list = aStar(map, path_start, (mouse_pos_x//32, mouse_pos_y//32))
        if point_list is not None :
            for coor in point_list:
                coor = (coor[0]*32 + 16, coor[1]*32 + 16)
                pg.draw.circle(WIN,"black",coor,5,5)


        
        pg.display.update()    # Permet d'afficher les changements faits dans la boucle a l'ecrant
    
    pg.quit()   # Ferme la fenetre si la boucle while s'arrete 


if __name__=='__main__':
    main()
