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
from camera import Camera
from player import Player
from goblin import Goblin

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
GOBLIN_IMG = image_loader("assets/images/goblin.png")

# =====================
# === SPRITE GROUPS ===
# =====================
tilegroup = pg.sprite.Group()
playergroup = pg.sprite.Group()
goblingroup = pg.sprite.Group()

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
    player = Player(map, PLAYER_IMG,(0, 0),(32, 32))
    playergroup.add(player)

    # === GENERE UN GOBLIN ===
    goblin = Goblin(map, GOBLIN_IMG, (2*32, 2*32), (32, 32))
    goblingroup.add(goblin)
    goblin = Goblin(map, GOBLIN_IMG, (3*32, 5*32), (32, 32))
    goblingroup.add(goblin)

    # === CAMERA ===
    camera = Camera(player.get_pos())
    camera_gap = (0,0) # Correspond au decalage total cause par la camera (en px)

    nbr_of_turn_monster = 0
    nbr_of_turn_player = 0
        # Recupere une liste des positions des entites
    mob_coordinates = []


    for goblin in goblingroup:
        mob_coordinates.append(goblin.get_current_cell())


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
                        player.set_end_pos((x, y))
                        player.set_is_moving(True)

            
            # Change entre la camera libre et la camera centre sur le joueur
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_SPACE:
                    if camera.get_is_camera_free():
                        camera.toggle_camera_on_player()
                    else :
                        camera.toggle_free_camera()


        # === UPDATE LES SPRITES ===        
        if camera.get_is_camera_free():
            camera_gap = camera.update(WIN,key_pressed, deltatime)
        else:
            camera_gap = camera.update(WIN, key_pressed, deltatime, player.get_pos())


        tilegroup.update(camera_gap)

        turn = player.update(deltatime, camera_gap, mob_coordinates)

        for goblin in goblingroup:
            previous_pos = goblin.update(deltatime, camera_gap, player.get_current_cell(), player.get_previous_cell(), turn, mob_coordinates)
            if previous_pos is not None and previous_pos in mob_coordinates :
                mob_coordinates.remove(previous_pos)
                mob_coordinates.append(goblin.get_current_cell())


        # === DRAW LES SPRITES === 
        tilegroup.draw(WIN)
        playergroup.draw(WIN)
        goblingroup.draw(WIN)



        # !!! === DEBUGAGE === !!!
        # Affiche les points du pathfinder

        if mob_coordinates is not None :
            for coor in mob_coordinates:
                coor = (coor[0]*32 + 16 + camera_gap[0], coor[1]*32 + 16 + camera_gap[1])
                pg.draw.circle(WIN,"black",coor,5,5)

        var = player.get_previous_cell()
        pg.draw.circle(WIN,"green",(var[0]*32 + 16 + camera_gap[0], var[1]*32+ 16 + camera_gap[1]),5,5)

        pg.display.update()    # Permet d'afficher les changements faits dans la boucle a l'ecrant
    
    pg.quit()   # Ferme la fenetre si la boucle while s'arrete 


if __name__=='__main__':
    main()
