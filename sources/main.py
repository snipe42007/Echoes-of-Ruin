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
from button import Button
from text_handler import Text
from usefull_fonctions import image_loader
from event_listener import generate_map, generate_goblin, create_button
from camera import Camera
from player import Player
from exit import Exit
from entity import Entity
from cursor import CellSelector
from game_loop import game_loop
from menu_loop import menu_loop
from settings_loop import settings_loop
from tile import *
from spawn import get_all_spawn_pos, get_random_spawn_pos

# === INIT PYGAME ===
pg.init()
info_object = pg.display.Info()
# Constantes
WIDTH, HEIGHT = info_object.current_w, info_object.current_h  # Taille de la fenetre
WIDTH, HEIGHT = 1920, 1080
# Creation de la fenetre
pg.display.set_caption("Rogue-like")


screen = pg.display.set_mode((WIDTH, HEIGHT), flags=pg.FULLSCREEN, vsync=1)
FPS = 60


# Images
PLAYER_IMG = image_loader("sources/assets/images/debug/debug_entity/player.png")
BLUE_CELL_SELECTOR = image_loader("sources/assets/images/useful/select_cell_blue.png")
RED_CELL_SELECTOR = image_loader("sources/assets/images/useful/select_cell_red.png")

path = "sources/assets/images/items/weapons/"
DEFAULT = pg.image.load("sources/assets/images/items/others/gold_coin.png")
SWORD = pg.image.load(path + "Sword.png")
CLUB = pg.image.load(path + "Wooden_club.png")
SPIKED_CLUB = pg.image.load(path + "Spiked_wooden_club.png")
BIG_SWORD = pg.image.load(path + "Greatsword.png")
BF_SWORD = pg.image.load(path + "Heavy_greatsword.png")
SCIMITAR = pg.image.load(path + "Scimitar.png")
SPEAR = pg.image.load(path + "Goblin_spear.png")
D_DAGGER = pg.image.load(path + "Double_dagger.png")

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
    run = True  # Booleen permetant au jeu de tourner
    clock = pg.time.Clock()  # Permet de limiter le framerate
    mob_cell_pos = []

    all_spawn_cell_pos = generate_map(tile_group)

    exit = Exit(D_DAGGER, get_random_spawn_pos(all_spawn_cell_pos))
    Entity.FPS = FPS
    # === GENERE LE PLAYER ===
    player = Player(PLAYER_IMG, get_random_spawn_pos(all_spawn_cell_pos))
    inv_viewer = InventoryViewer(player.inventory, (WIDTH, HEIGHT))

    # === GENERE DES GOBLIN ===
    generate_goblin(goblin_group, all_spawn_cell_pos, mob_cell_pos)

    # === GENERE LA CAMERA ===
    camera = Camera()
    camera_gap = (
        player.get_px_pos()
    )  # Correspond au decalage total cause par la camera (en px)

    # === GENERE LE CURSEUR ===
    cursor = CellSelector(BLUE_CELL_SELECTOR, RED_CELL_SELECTOR, (0, 0))
    cursor.set_alpha(100)

    # === GENERE DES ARMES AU SOL ===
    droped_item_group.add(
        DropedItem(
            EquipableItem(
                "Epee Lourde",
                BIG_SWORD,
                "main_weapon",
                False,
                attack=20,
                movement_time=+10,
            ),
            get_random_spawn_pos(all_spawn_cell_pos),
        )
    )
    droped_item_group.add(
        DropedItem(
            ConsumableItem(
                "Pain",
                DEFAULT,
                5,
                10,
                True,
                [
                    StatusEffect("Heal", 1, False, health=10),
                    StatusEffect("Boost de vitesse", 1, True, movement_time=-10),
                ],
            ),
            get_random_spawn_pos(all_spawn_cell_pos),
        )
    )
    
    
    button_list = create_button("Jouer", "Parametres", "Quitter")
    # === AUTRE ===
    # Recupere une liste des positions des entites

    pause = False
    mode = "main_menu"

    # =========================
    # === BOUCLE PRINCIPALE ===
    # =========================

    while run:
        match mode:
            case "main_menu":
                run, mode = menu_loop(
                    screen,
                    clock, 
                    run, 
                    mode,
                    button_list)
            
            case "settings":
                run, mode = settings_loop(
                    screen,
                    clock, 
                    run, 
                    mode, 
                    button_play,
                    button_settings,
                    button_quit)
                
            case "game":
                run, mode, camera_gap = game_loop(
                    screen,
                    clock,
                    camera,
                    player,
                    cursor,
                    tile_group,
                    text_group,
                    goblin_group,
                    droped_item_group,
                    mob_cell_pos,
                    camera_gap,
                    WIDTH,
                    HEIGHT,
                    exit,
                )

            case "inventory":
                run, mode = inventory_view_loop(
                    screen,
                    clock,
                    inv_viewer,
                    player,
                    WIDTH,
                    HEIGHT,
                )
            case "create_level":
                print("exited")

    pg.quit()  # Ferme la fenetre si la boucle while s'arrete


if __name__ == "__main__":
    main()
