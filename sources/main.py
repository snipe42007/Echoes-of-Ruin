# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg
import random as rdm

# Importation des fichiers secondaires
from usefull_fonctions import *
from block import Block
from map import *

# === INIT PYGAME ===
pg.init()
# --- Constantes ---
WIDTH,HEIGHT = 800,800  # Taille de la fenetre
FPS = 60
# --- Creation de la fenetre ---
pg.display.set_caption("Rogue-like")
WIN = pg.display.set_mode((WIDTH,HEIGHT)) # Creer la fenetre dans la variable WIN



# ==============
# === GROUPS ===
# ==============
blockgroup = pg.sprite.Group() # Contient les blocks



# ============================
# === FONCTIONS AUXILIERES ===
# ============================

def draw_bg(color="black"):
    """Remplie la fenetre de la couleur choisie.
    Prend des mots clees ou un tuple (R,G,B)"""
    WIN.fill(color)



# =====================
# === FONCTION MAIN ===
# =====================

def main():
    # =====================
    # === PRELIMINAIRES ===
    # =====================
    
    run = True   # Booleen permetant au jeu de tourner
    clock = pg.time.Clock()  # Permet de limiter le framerate
   
    # Listes des templates
    templates_list = [[[2,0,2],[2,0,2],[2,0,2]],
                  [[0,2,2],[2,0,2],[2,2,0]],
                  [[2,2,2],[2,0,2],[2,2,2]],
                  [[2,2,2],[0,0,0],[2,2,2]],
                  [[2,2,2,2],[2,0,0,2],[2,0,0,2],[2,2,2,2]]
                  ]
    
    map  = map_generator(WIN, blockgroup, 10, 3, templates_list, 4) # Map principale
    


    # =========================
    # === BOUCLE PRINCIPALE ===
    # =========================
    while run :   # <-- Tant que run est vrai, le jeu continue de tourner

        # === CLOCK ET DELTATIME ===
        deltatime = clock.tick(FPS) * 0.001  # Garantit un deplacement en pixel/sec constant
        draw_bg() # Rend le fond noir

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
        
        # === UPDATE LA FENETRE ===
        pg.display.update()    # Permet d'afficher les changements faits dans la boucle a l'ecrant
    pg.quit()   # Ferme la fenetre si la boucle while s'arrete 
main()