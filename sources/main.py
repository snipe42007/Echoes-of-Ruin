# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg
import random as rdm

# Importation des fichiers secondaires
from map_generator import map_generator, add_entities_to_groups
from template import get_random_list_of_templates
from usefull_fonctions import *
from camera import Camera
from player import Player
from goblin import Goblin
from tile import *

# === INIT PYGAME ===
pg.init()
# Constantes
WIDTH,HEIGHT = 800,800  # Taille de la fenetre
# Creation de la fenetre
pg.display.set_caption("Rogue-like")
WIN = pg.display.set_mode((WIDTH,HEIGHT))

# === FONCTIONS === 

def draw_bg(color="black"):
    """Remplie la fenetre de la couleur choisie.
    Prend des mots clees ou un tuple (R,G,B)"""
    WIN.fill(color)


# === VARIABLES ET CONSTANTES ===

# --- Constantes ---
# FPS
FPS = 60


# Images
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
    templates_list = get_random_list_of_templates(5)

    # === GENERE LA MAP ET LES COULOIRS ===
    map = map_generator(templates_list) # Map principale
    map = add_entities_to_groups(map, tilegroup)

    # === GENERE LE PLAYER ===
    Player.FPS = FPS
    Player.MAP = map
    spawn_pos = (rdm.choices(templates_list))[0].origin
    player = Player(PLAYER_IMG, (spawn_pos[0]*32, spawn_pos[1]*32), (32, 32))
    playergroup.add(player)

    # === GENERE DES GOBLIN ===
    Goblin.FPS = FPS
    Goblin.MAP = map
    goblingroup.add(Goblin(GOBLIN_IMG, (2*32, 2*32), (32, 32)))
    goblingroup.add(Goblin(GOBLIN_IMG, (3*32, 5*32), (32, 32)))

    # === CAMERA ===
    camera = Camera(player.get_pos())
    camera_gap = (0,0) # Correspond au decalage total cause par la camera (en px)

    
    # Recupere une liste des positions des entites
    mob_cell_pos = []

    for goblin in goblingroup:
        mob_cell_pos.append(goblin.get_current_cell())


    # =========================
    # === BOUCLE PRINCIPALE ===
    # =========================
    while run :   # <-- Tant que run est vrai, le jeu continue de tourner
        draw_bg()
        
        # --- CLOCK ET DELTATIME ---
        deltatime = clock.tick(FPS) * 0.001  # Garantit un deplacement en pixel/sec constant
        
        # --- Interaction entre entites ---
        player_raw_damage = None


        # === INPUTS ===
        key_pressed = pg.key.get_pressed()   # Recupere les touches pressees
        mouse_pos_x, mouse_pos_y = pg.mouse.get_pos()       # Recupere la position de la sourie
        # Recupere la position absolue de la souris (sera utile quand on aura des boutons a clic)
        abs_mouse_pos = (mouse_pos_x, mouse_pos_y)
        # Recupere la position relative a camera_gap (utile pour le pathfinder)
        relative_mouse_pos = (mouse_pos_x - camera_gap[0], mouse_pos_y - camera_gap[1])

        if relative_mouse_pos[0] >= 0 and relative_mouse_pos[1] >= 0: 
            mouse_cell_x, mouse_cell_y = relative_mouse_pos[0]//32, relative_mouse_pos[1]//32

        # === EVENTS ===
        for event in pg.event.get(): # Recupere tous les event chaque frame
            if event.type == pg.QUIT : # Permet de fermet la fenetre
                run = False

            # --- MOUSE ---
            # Set le nouveau point de depart du pathfinder lors d'un clic sourie
            if event.type == pg.MOUSEBUTTONDOWN :

                if event.button == 3 : # Clic droit
                        player.set_end_pos((mouse_cell_x, mouse_cell_y))
                        player.set_is_moving(True)

                if event.button == 1 : # Clic Gauche
                    if (mouse_cell_x, mouse_cell_y) in mob_cell_pos :
                        player_raw_damage = player.attack_a_mob((mouse_cell_x, mouse_cell_y))

            # Change entre la camera libre et la camera centre sur le joueur
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_SPACE:
                    if camera.get_is_camera_free():
                        camera.toggle_camera_on_player()
                    else :
                        camera.toggle_free_camera()


        # === UPDATE LES SPRITES ===     

        # --- Camera ---  
        if camera.get_is_camera_free():
            camera_gap = camera.update(WIN,key_pressed, deltatime)
        else:
            camera_gap = camera.update(WIN, key_pressed, deltatime, player.get_pos())

        # --- Tiles ---
        tilegroup.update(camera_gap)

        # --- Player ---
        turn = player.update(deltatime, camera_gap, mob_cell_pos)
        
        # --- Goblins ---
        # Update chaque goblin du group
        for goblin in goblingroup:
            # Si le goblin a pris des degats
            if player_raw_damage is not None and goblin.get_current_cell() == (mouse_cell_x, mouse_cell_y) :
                goblin.take_damage(player_raw_damage)
            # Update le goblin
            previous_pos, raw_damage_to_player = goblin.update(
                deltatime, camera_gap, player.get_current_cell(), turn, mob_cell_pos
                )
            # Change les positions des goblins
            if previous_pos is not None and previous_pos in mob_cell_pos :
                mob_cell_pos.remove(previous_pos)
                if goblin.get_is_alive() :
                    mob_cell_pos.append(goblin.get_current_cell())
            # Gere les attaque vers le joueur
            if raw_damage_to_player is not None :
                player.take_damage(raw_damage_to_player) # Applique les degats au joueur


        # === DRAW LES SPRITES === 
        tilegroup.draw(WIN)
        playergroup.draw(WIN)
        goblingroup.draw(WIN)


        # !!! === DEBUGAGE === !!!
        # Affiche les point occupee par les mobs
        if mob_cell_pos is not None :
            for coor in mob_cell_pos:
                coor = (coor[0]*32 + 16 + camera_gap[0], coor[1]*32 + 16 + camera_gap[1])
                pg.draw.circle(WIN,"black",coor,5,5)

        pg.display.update()  # Permet d'afficher les changements faits dans la boucle

    
    pg.quit()   # Ferme la fenetre si la boucle while s'arrete 


if __name__=='__main__':
    main()
