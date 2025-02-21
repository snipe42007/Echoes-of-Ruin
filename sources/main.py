# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg

# Importation des fichiers secondaires
from item import Inventory, Item, UnstackableItem, ConsumableItem, EquipableItem
from template import get_random_list_of_templates
from usefull_fonctions import image_loader
from map_generator import map_generator
from text_handler import TextHandler
from camera import Camera
from player import Player
from goblin import Goblin
from cursor import CellSelector
from tile import *

# === INIT PYGAME ===
pg.init()
info_object = pg.display.Info()
# Constantes
WIDTH,HEIGHT = info_object.current_w, info_object.current_h  # Taille de la fenetre
print(WIDTH,HEIGHT)
# Creation de la fenetre
pg.display.set_caption("Rogue-like")


# FULLSCREEN permet d'etre en plein ecran
# SCALED force le jeu a occuper seulement la taille donnee de l'ecran 
# (meme s'il est redimentionee)
screen = pg.display.set_mode((WIDTH,HEIGHT),flags=pg.FULLSCREEN,vsync=1)
# === FONCTIONS === 

def draw_bg(color="black"):
    """Remplie la fenetre de la couleur choisie.
    Prend des mots clees ou un tuple (R,G,B)"""
    screen.fill(color)

def change_display(is_window_fullscreen:bool):
    global screen
    if is_window_fullscreen :
        screen = pg.display.set_mode((WIDTH, HEIGHT-60), flags=pg.RESIZABLE, vsync=1)
    else :
        screen = pg.display.set_mode((WIDTH,HEIGHT),flags=pg.FULLSCREEN,vsync=1)

# === VARIABLES ET CONSTANTES ===

# --- Constantes ---
# FPS
FPS = 60


# Images
PLAYER_IMG = image_loader("../assets/images/player.png")
GOBLIN_IMG = image_loader("../assets/images/goblin.png")
BLUE_CELL_SELECTOR = image_loader("../assets/images/select_cell_blue.png")
RED_CELL_SELECTOR = image_loader("../assets/images/select_cell_red.png")


# =====================
# === SPRITE GROUPS ===
# =====================
tilegroup = pg.sprite.Group()
playergroup = pg.sprite.Group()
goblingroup = pg.sprite.Group()
textgroup = pg.sprite.Group()

# =========================
# === BOUCLE PRINCIPALE ===
# =========================
def main():

    # === PRELIMINAIRES ===
    run = True   # Booleen permetant au jeu de tourner
    clock = pg.time.Clock()  # Permet de limiter le framerate
    is_window_fullscreen = True
   
    # Listes des templates
    templates_list = get_random_list_of_templates(5)
    
    # === GENERE LA MAP ET LES COULOIRS ===
    map = map_generator(templates_list, tilegroup) # Map principale

    # === GENERE LE PLAYER ===
    Player.FPS = FPS
    Player.MAP = map
    player = Player( PLAYER_IMG,(0, 0),(32, 32))
    playergroup.add(player)
    player.add_item(EquipableItem("Sword", "main_weapon", attack=20))
    player.equipe_item(0)
    print(player.dic_equiped_item)
    print(player.inventory)
    print("==========================")
    player.unequipe_item("main_weapon")
    print(player.dic_equiped_item)
    print(player.dic_base_stats)
    print(player.dic_stats)
    print(player.inventory)

    # === GENERE DES GOBLIN ===
    Goblin.FPS = FPS
    Goblin.MAP = map
    goblingroup.add(Goblin(GOBLIN_IMG, (2*32, 2*32), (32, 32)))
    goblingroup.add(Goblin(GOBLIN_IMG, (3*32, 5*32), (32, 32)))

    # === GENERE LA CAMERA ===
    zoom = 1
    is_changing_zoom = False
    is_changing_camera_mode = False
    camera = Camera()
    camera_gap = (0,0) # Correspond au decalage total cause par la camera (en px)

    # === GENERE LE CURSEUR ===
    cursor = CellSelector(BLUE_CELL_SELECTOR, RED_CELL_SELECTOR, (0, 0))
    cursor.set_alpha(100)
    
    # Recupere une liste des positions des entites
    mob_cell_pos = []

    for goblin in goblingroup:
        mob_cell_pos.append(goblin.get_current_cell())
    
    # =========================
    # === BOUCLE PRINCIPALE ===
    # =========================
    while run :   # <-- Tant que run est vrai, le jeu continue de tourner


        # =====================
        # === PRELIMINAIRES ===
        # =====================
        
        is_changing_zoom = False
        is_changing_camera_mode = False
        
        # --- CLOCK ET DELTATIME ---
        deltatime = clock.tick(FPS) * 0.001  # Garantit un deplacement en pixel/sec constant
        
        # --- Interaction entre entites ---
        player_attack_data = None


        # ==============
        # === INPUTS ===
        # ==============
        key_pressed = pg.key.get_pressed()   # Recupere les touches pressees
        mouse_pos_x, mouse_pos_y = pg.mouse.get_pos()       # Recupere la position de la sourie
        # Recupere la position absolue de la souris (sera utile quand on aura des boutons a clic)
        abs_mouse_pos = (mouse_pos_x, mouse_pos_y)
        # Recupere la position relative a camera_gap (utile pour le pathfinder)
        relative_mouse_pos = (mouse_pos_x- (camera_gap[0])*zoom , mouse_pos_y - (camera_gap[1])*zoom)
        if relative_mouse_pos[0] >= 0 and relative_mouse_pos[1] >= 0: 
            mouse_cell = relative_mouse_pos[0]//(32*zoom), relative_mouse_pos[1]//(32*zoom)


        # ==============
        # === EVENTS ===
        # ==============
        for event in pg.event.get(): # Recupere tous les event chaque frame
            if event.type == pg.QUIT : # Permet de fermet la fenetre
                run = False

            # === SOURIE ===
            # Set le nouveau point de depart du pathfinder lors d'un clic sourie
            if event.type == pg.MOUSEBUTTONDOWN :

                if event.button == 3 : # Clic droit
                        player.set_end_pos(mouse_cell)
                        player.set_is_moving(True)

                if event.button == 1 : # Clic Gauche
                    if mouse_cell in mob_cell_pos :
                        player_attack_data= player.attack_a_mob(mouse_cell)

            # === CLAVIER ===
            if event.type == pg.KEYDOWN:
                # MODE PLEIN ECRAN
                if event.key == pg.K_F11 or event.key == pg.K_ESCAPE:
                    change_display(is_window_fullscreen)
                    is_window_fullscreen = not is_window_fullscreen

            # --- CAMERA ---
            # Change entre la camera libre et la camera centre sur le joueur        
                if event.key == pg.K_SPACE:
                    if camera.get_is_camera_free():
                        camera.toggle_camera_on_player(screen, player.get_pos())
                    else :
                        camera.toggle_free_camera()
                    is_changing_camera_mode = True
            
            # --- ZOOM ---
                # Zoom in 
                if event.key == pg.K_UP :
                    if zoom <= 4 :
                        zoom += 1
                        is_changing_zoom = True
                        Player.zoom = zoom
                        Goblin.zoom = zoom
                        Ground.zoom = zoom
                        Block.zoom = zoom
                        Wall.zoom = zoom
                        TextHandler.zoom = zoom
                        camera.current_zoom = zoom
                        cursor.set_zoom(zoom)
                # Zoom out
                if event.key == pg.K_DOWN :
                    if zoom > 1 :
                        zoom -= 1
                        is_changing_zoom = True
                        Player.zoom = zoom
                        Goblin.zoom = zoom
                        Ground.zoom = zoom
                        Block.zoom = zoom
                        Wall.zoom = zoom
                        TextHandler.zoom = zoom
                        camera.current_zoom = zoom
                        cursor.set_zoom(zoom)


        # ==========================
        # === UPDATE LES SPRITES ===
        # ==========================

        # === CAMERA ===  
        if camera.get_is_camera_free():
            camera_gap = camera.update(screen,key_pressed, deltatime)
        else:
            camera_gap = camera.update(screen, key_pressed, deltatime, player.get_pos())


        # === TILE ===
        for tile in tilegroup:
            # S'il y a un zoom
            if is_changing_zoom:
                tile.zoom_img()
            tile.update(camera_gap)


        # === PLAYER ===
        # S'il y a un zoom
        if is_changing_zoom:
                player.zoom_img()
        action_points = player.update(deltatime, camera_gap, mob_cell_pos)
        
        
        # === GOBLIN ===
        # Update chaque goblin du group
        for goblin in goblingroup:
            # Si le goblin a pris des degats
            if player_attack_data is not None and goblin.get_current_cell() == mouse_cell :
                textgroup.add(
                    TextHandler(
                        "arial", str(goblin.take_damage(player_attack_data)),
                        "red", (8,10), goblin.get_current_cell(), (0,-1), 2
                        )
                    )
                
            # S'il y a un zoom
            if is_changing_zoom :
                goblin.zoom_img()

            # --- Update le goblin ---
            previous_pos, mob_attack_data = goblin.update(
                deltatime, camera_gap, player.get_current_cell(), action_points, mob_cell_pos
                )
            
            # Change les positions des goblins dans mob_coordinates
            if previous_pos is not None and previous_pos in mob_cell_pos :
                mob_cell_pos.remove(previous_pos)
                if goblin.get_is_alive() :
                    mob_cell_pos.append(goblin.get_current_cell())
            # Gere les attaque vers le joueur
            if mob_attack_data[0] is not None :
                # Applique les degats au joueur
                textgroup.add(
                    TextHandler(
                        "arial", str(player.take_damage(mob_attack_data)),
                        "red", (8,10), player.get_current_cell(), (0,-1), 2
                        )
                    )

        # === TEXT HANDLER ===
        for text in textgroup:
            # S'il y a un zoom
            if is_changing_zoom:
                text.zoom_img()
            text.update(deltatime,camera_gap)


        # === CURSOR ===
        cursor.update(camera_gap, mouse_cell, mob_cell_pos)
        

        # ========================
        # === DRAW LES SPRITES ===
        # ========================

        # Permet de skip la frame que la camera a besoins pour se màj
        # J'ai rien trouve d'autre pour l'instant, dsl
        if not is_changing_zoom and not is_changing_camera_mode:
            draw_bg()
            tilegroup.draw(screen)
            playergroup.draw(screen)
            goblingroup.draw(screen)
            textgroup.draw(screen)
            cursor.draw(screen)
            

            # !!! ================ !!!
            # !!! === DEBUGAGE === !!!
            # !!! ================ !!!
            # Affiche les point occupee par les mobs
            if mob_cell_pos is not None :
                for coor in mob_cell_pos:
                    coor = ((coor[0]*32 + 16 + camera_gap[0])*zoom, (coor[1]*32 + 16 + camera_gap[1])*zoom)
                    pg.draw.circle(screen,"black",coor,5,5)

        pg.display.update()  # Permet d'afficher les changements faits dans la boucle
    pg.quit()   # Ferme la fenetre si la boucle while s'arrete 
    pg.quit()

if __name__=='__main__':
    main()