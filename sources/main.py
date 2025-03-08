# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg

# Importation des fichiers secondaires
from item import ConsumableItem, EquipableItem, DropedItem
from inventory_loop import InventoryViewer, inventory_view_loop
from status_effect import StatusEffect
from template import get_random_list_of_templates
from usefull_fonctions import image_loader
from map_generator import map_generator
from camera import Camera
from player import Player
from goblin import Goblin
from entity import Entity
from cursor import CellSelector
from game_loop import game_loop
from tile import *
from spawn import get_all_spawn_pos, get_random_spawn_pos

# === INIT PYGAME ===
pg.init()
info_object = pg.display.Info()
# Constantes
WIDTH,HEIGHT = info_object.current_w, info_object.current_h  # Taille de la fenetre

# Creation de la fenetre
pg.display.set_caption("Rogue-like")


# FULLSCREEN permet d'etre en plein ecran
# SCALED force le jeu a occuper seulement la taille donnee de l'ecran 
# (meme s'il est redimentionee)
screen = pg.display.set_mode((WIDTH,HEIGHT),flags=pg.FULLSCREEN,vsync=1)
# === FONCTIONS === 

# === VARIABLES ET CONSTANTES ===

# --- Constantes ---
# FPS
FPS = 30


# Images
PLAYER_IMG = image_loader("../assets/images/debug/debug_entity/player.png")
GOBLIN_IMG = image_loader("../assets/images/debug/debug_entity/goblin.png")
BLUE_CELL_SELECTOR = image_loader("../assets/images/useful/select_cell_blue.png")
RED_CELL_SELECTOR = image_loader("../assets/images/useful/select_cell_red.png")

path = "../assets/images/items/weapons/"
DEFAULT = pg.image.load("../assets/images/items/others/gold_coin.png")
SWORD = pg.image.load(path+"Sword.png")
CLUB = pg.image.load(path+"Wooden_club.png")
SPIKED_CLUB = pg.image.load(path+"Spiked_wooden_club.png")
BIG_SWORD = pg.image.load(path+"Greatsword.png")
BF_SWORD =pg.image.load(path+"Heavy_greatsword.png")
SCIMITAR = pg.image.load(path+"Scimitar.png")
SPEAR =pg.image.load(path+"Goblin_spear.png")
D_DAGGER =pg.image.load(path+"Double_dagger.png")

# =====================
# === SPRITE GROUPS ===
# =====================
tile_group = pg.sprite.Group()
goblin_group = pg.sprite.Group()
droped_item_group = pg.sprite.Group()
text_group = pg.sprite.Group()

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
    map = map_generator(templates_list, tile_group) # Map principale
    all_spawn_pos = get_all_spawn_pos(map)
    
    Entity.FPS = FPS
    Entity.MAP = map

    # === GENERE LE PLAYER ===
    player = Player( PLAYER_IMG, get_random_spawn_pos(all_spawn_pos), (32, 32))
    inv_viewer = InventoryViewer(player.inventory, (WIDTH,HEIGHT))


    # === GENERE DES GOBLIN ===
    nb_goblin = 2
    for _ in range(nb_goblin):
        goblin_group.add(Goblin(GOBLIN_IMG, get_random_spawn_pos(all_spawn_pos), (32, 32)))

    # === GENERE LA CAMERA ===
    camera = Camera()
    camera_gap = (0,0) # Correspond au decalage total cause par la camera (en px)

    # === GENERE LE CURSEUR ===
    cursor = CellSelector(BLUE_CELL_SELECTOR, RED_CELL_SELECTOR, (0, 0))
    cursor.set_alpha(100)

    # === GENERE DES ARMES AU SOL ===
    droped_item_group.add(DropedItem(
        EquipableItem(
            "Epee Lourde", BIG_SWORD, "main_weapon"
            ,False,attack=20, movement_speed=+10
        ),get_random_spawn_pos(all_spawn_pos)
    ))
    droped_item_group.add(DropedItem(
        ConsumableItem(
            "Pain", DEFAULT, 5,
            10, True, [
                StatusEffect("Heal", 1, True, health=10),
                StatusEffect("Boost de vitesse", 1, False, movement_speed=-10)
            ]
        ),get_random_spawn_pos(all_spawn_pos)
    ))
    
    # === AUTRE ===
    # Recupere une liste des positions des entites
    mob_cell_pos = []

    for goblin in goblin_group:
        mob_cell_pos.append(goblin.get_current_cell())

    pause = False
    mode = "game"


    # =========================
    # === BOUCLE PRINCIPALE ===
    # =========================

    while run :   # <-- Tant que run est vrai, le jeu continue de tourner


        if mode == "game" :
            run, mode, is_window_fullscreen, camera_gap = game_loop(
                        screen, clock, camera, player, cursor, tile_group,
                        text_group, goblin_group, droped_item_group,
                        mob_cell_pos, camera_gap, is_window_fullscreen,
                        WIDTH, HEIGHT
                        )
            
        if mode == "inventory" :
            run, mode, is_window_fullscreen = inventory_view_loop(
                screen, clock, inv_viewer, player, is_window_fullscreen,
                WIDTH, HEIGHT
                )

        # # =====================
        # # === PRELIMINAIRES ===
        # # =====================
        
        # is_changing_zoom = False
        # is_changing_camera_mode = False
        
        # # --- CLOCK ET DELTATIME ---
        # deltatime = clock.tick(FPS) * 0.001  # Garantit un deplacement en pixel/sec constant
        
        # # --- Interaction entre entites ---
        # player_attack_data = None


        # # ==============
        # # === INPUTS ===
        # # ==============
        # key_pressed = pg.key.get_pressed()   # Recupere les touches pressees
        # mouse_pos_x, mouse_pos_y = pg.mouse.get_pos()       # Recupere la position de la sourie
        # # Recupere la position absolue de la souris (sera utile quand on aura des boutons a clic)
        # abs_mouse_pos = (mouse_pos_x, mouse_pos_y)
        # # Recupere la position relative a camera_gap (utile pour le pathfinder)
        # relative_mouse_pos = (mouse_pos_x- (camera_gap[0])*zoom , mouse_pos_y - (camera_gap[1])*zoom)
        # if relative_mouse_pos[0] >= 0 and relative_mouse_pos[1] >= 0: 
        #     mouse_cell = relative_mouse_pos[0]//(32*zoom), relative_mouse_pos[1]//(32*zoom)


        # # ==============
        # # === EVENTS ===
        # # ==============
        
        # # === MAIN EVENT ===
        # # Event qui doivent etre constement actifs
        # for event in pg.event.get(): # Recupere tous les event chaque frame
        #     if event.type == pg.QUIT : # Permet de fermet la fenetre
        #         run = False
        #     if event.type == pg.KEYDOWN:
        #         # MODE PLEIN ECRAN
        #         if event.key == pg.K_F11 or event.key == pg.K_ESCAPE:
        #             change_display(is_window_fullscreen)
        #             is_window_fullscreen = not is_window_fullscreen
            
        #     # === CLAVIER ===
        #     # --- CAMERA ---
        #     # Change entre la camera libre et la camera centre sur le joueur        
        #         if event.key == pg.K_SPACE:
        #             if camera.get_is_camera_free():
        #                 camera.toggle_camera_on_player(screen, player.get_pos())
        #             else :
        #                 camera.toggle_free_camera()
        #             is_changing_camera_mode = True
            
        #     # --- ZOOM ---
        #         # Zoom in 
        #         if event.key == pg.K_UP :
        #             if zoom <= 4 :
        #                 zoom += 1
        #                 is_changing_zoom = True
        #                 Entity.zoom = zoom
        #                 camera.current_zoom = zoom

        #         # Zoom out
        #         if event.key == pg.K_DOWN :
        #             if zoom > 1 :
        #                 zoom -= 1
        #                 is_changing_zoom = True
        #                 Entity.zoom = zoom
        #                 camera.current_zoom = zoom

        #         if event.key == pg.K_e :
        #             show_inventory = not show_inventory

        #     # === SOURIE ===
        #     # Set le nouveau point de depart du pathfinder lors d'un clic sourie
        #     if event.type == pg.MOUSEBUTTONDOWN :

        #         if event.button == 3 : # Clic droit
        #                 player.set_end_pos(mouse_cell)
        #                 player.set_is_moving(True)

        #         if event.button == 1 : # Clic Gauche
        #             if mouse_cell in mob_cell_pos :
        #                 player_attack_data= player.attack_a_mob(mouse_cell)

            


        # # ==========================
        # # === UPDATE LES SPRITES ===
        # # ==========================

        # # === CAMERA ===  
        # if camera.get_is_camera_free():
        #     camera_gap = camera.update(screen,key_pressed, deltatime)
        # else:
        #     camera_gap = camera.update(screen, key_pressed, deltatime, player.get_pos())


        # # === TILE ===
        # for tile in tile_group:
        #     # S'il y a un zoom
        #     if is_changing_zoom:
        #         tile.zoom_img()
        #     tile.update(camera_gap)

        # # === PLAYER ===
        # # S'il y a un zoom
        # if is_changing_zoom:
        #         player.zoom_img()
        # action_points = player.update(deltatime, camera_gap, mob_cell_pos, text_group)
        
        # for droped_item in droped_item_group :
        #     droped_item:DropedItem
        #     # S'il y a un zoom
        #     if is_changing_zoom:
        #         droped_item.zoom_img()
        #     droped_item.update(player, camera_gap, mob_cell_pos)


        # # === GOBLIN ===
        # # Update chaque goblin du group
        # for goblin in goblin_group:
        #     goblin:Goblin
        #     # Si le goblin a pris des degats
        #     if player_attack_data is not None and goblin.get_current_cell() == mouse_cell :
        #         goblin.take_damage(player_attack_data)
                
        #     # S'il y a un zoom
        #     if is_changing_zoom :
        #         goblin.zoom_img()

        #     # --- Update le goblin ---
        #     previous_pos, mob_attack_data = goblin.update(
        #         deltatime, camera_gap, player.get_current_cell(), action_points, mob_cell_pos,
        #         text_group
        #         )
            
        #     # Change les positions des goblins dans mob_coordinates
        #     if previous_pos is not None and previous_pos in mob_cell_pos :
        #         mob_cell_pos.remove(previous_pos)
        #         if goblin.get_is_alive() :
        #             mob_cell_pos.append(goblin.get_current_cell())
        #     # Gere les attaque vers le joueur
        #     if mob_attack_data[0] is not None :
        #         # Applique les degats au joueur
        #         player.take_damage(mob_attack_data)

        # # === TEXTGROUP ===
        # # S'il y a un zoom
        # if is_changing_zoom:
        #     for text in text_group :
        #         text.zoom_img()
        # text_group.update(deltatime, camera_gap)

        # # === CURSOR ===
        # # S'il y a un zoom
        # if is_changing_zoom:
        #     cursor.zoom_img()
        # cursor.update(camera_gap, mouse_cell, mob_cell_pos)
        

        # # ========================
        # # === DRAW LES SPRITES ===
        # # ========================

        # # Permet de skip la frame que la camera a besoins pour se màj
        # # J'ai rien trouve d'autre pour l'instant, dsl
        # if not is_changing_zoom and not is_changing_camera_mode:
        #     draw_bg()
        #     tile_group.draw(screen)
        #     player.draw(screen)

        #     for droped_item in droped_item_group :
        #         if not droped_item.is_hidden :
        #             droped_item.draw(screen)
        #     goblin_group.draw(screen)
        #     text_group.draw(screen)
        #     cursor.draw(screen)
            

        # pg.display.update()  # Permet d'afficher les changements faits dans la boucle



    pg.quit()   # Ferme la fenetre si la boucle while s'arrete 



if __name__=='__main__':
    main()