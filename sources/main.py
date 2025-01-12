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
from player import Player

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
FRAME_LENGHT = 1 / FPS
PLAYER_IMG = image_loader("assets/images/player.png")


# =====================
# === SPRITE GROUPS ===
# =====================
tilegroup = pg.sprite.Group()
playergroup = pg.sprite.Group()

# =========================
# === BOUCLE PRINCIPALE ===
# =========================
def main():

    # === PRELIMINAIRES ===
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

    # === GENERE LE PLAYER ===
    player = Player(PLAYER_IMG,(0, 0),(32, 32))
    playergroup.add(player)

    # === CAMERA ===
    
    camera_gap = (0,0) # Correspond au decalage total cause par la camera (en px)

    # !!! === DEBUGAGE === !!!
    # Init le start du pathfinder
    path_start = (0,0)


    # =========================
    # === BOUCLE PRINCIPALE ===
    # =========================
    while run :   # <-- Tant que run est vrai, le jeu continue de tourner
        draw_bg()
        
        # --- CLOCK ET DELTATIME ---
        deltatime = clock.tick(FPS) * 0.001  # Garantit un deplacement en pixel/sec constant


        # === INPUTS ===
        key_pressed = pg.key.get_pressed()   # Recupere les touches pressees
        mouse_pos_x, mouse_pos_y = pg.mouse.get_pos()       # Recupere la position de la sourie
        # Recupere la position absolue de la souris (sera utile quand on aura des boutons a clicker)
        abs_mouse_pos = (mouse_pos_x, mouse_pos_y)
        # Recupere la position relative a camera_gap (utile pour le pathfinder)
        relative_mouse_pos = (mouse_pos_x - camera_gap[0], mouse_pos_y - camera_gap[1])

        # --- CAMERA LIBRE (DEV) ---
        # Permet de se deplacer en camera libre sur la map 
        # Ce n est qu une illusion car on decale en realite tous les elmt vers la direction inverse
        camera_movement = [0,0]
        camera_speed = 300 * deltatime  # Vitesse de la camera en pixel/sec (300px/sec)
        if key_pressed[pg.K_z] : # Ce qui entre crochet est la touche demandee, le tout est un booleen
            camera_movement[1] += camera_speed
        if key_pressed[pg.K_s] :
            camera_movement[1] -= camera_speed
        if key_pressed[pg.K_q]:
            camera_movement[0] += camera_speed
        if key_pressed[pg.K_d] :
            camera_movement[0] -= camera_speed
        camera_gap = (round(camera_gap[0] + camera_movement[0]), 
                      round(camera_gap[1] + camera_movement[1]))


        # === EVENTS ===
        for event in pg.event.get(): # Recupere tous les event chaque frame
            if event.type == pg.QUIT : # Permet de fermet la fenetre
                run = False

            # !!! === DEBUGAGE === !!!
            # Set le nouveau point de depart du pathfinder lors d'un clic sourie
            if event.type == pg.MOUSEBUTTONDOWN :
                if relative_mouse_pos[0] >= 0 and relative_mouse_pos[1] >= 0:
                    x,y = relative_mouse_pos[0]//32, relative_mouse_pos[1]//32
                    if x >= 0 and y >= 0:
                        player.find_path(map, (x, y))
                        


        # === UPDATE LES SPRITES ===
        tilegroup.update(camera_movement)
        playergroup.update(camera_movement,camera_gap, deltatime)

        # === DRAW LES SPRITES === 
        tilegroup.draw(WIN)
        playergroup.draw(WIN)



        # !!! === DEBUGAGE === !!!
        # Affiche les points du pathfinder
        if relative_mouse_pos[0] >= 0 and relative_mouse_pos[1] >= 0:
            point_list = player.get_current_path()
            if point_list is not None :
                for coor in point_list:
                    coor = (coor[0]*32 + 16 + camera_gap[0], coor[1]*32 + 16 + camera_gap[1])
                    pg.draw.circle(WIN,"black",coor,5,5)

        pg.display.update()    # Permet d'afficher les changements faits dans la boucle a l'ecrant
    
    pg.quit()   # Ferme la fenetre si la boucle while s'arrete 


if __name__=='__main__':
    main()
