# Echoes of Ruin
# Rhein, Corbeil, Magnaudeix, Godin
# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg

# Importation des fichiers secondaires
from inventory_loop import inventory_view_loop
from text_handler import Text
from event_listener import create_button
from level_generator import level_generator_loop
from game_loop import game_loop
from menu_loop import menu_loop
from settings_loop import settings_loop
from tile import *
from game_over_loop import game_over_loop
from pause_loop import pause_loop
from level_editor_tut import level_editor_loop

# === INIT PYGAME ===
pg.init()
info_object = pg.display.Info()
# Constantes
WIDTH, HEIGHT = info_object.current_w, info_object.current_h  # Taille de la fenetre
WIDTH, HEIGHT = 1920, 1080
# Creation de la fenetre
pg.display.set_caption("Rogue-like")


screen = pg.display.set_mode((WIDTH, HEIGHT), flags=pg.FULLSCREEN, vsync=1)
FPS = 30


# =========================
# === BOUCLE PRINCIPALE ===
# =========================
def main():
    
    WIDTH, HEIGHT = screen.get_size()

    # === PRELIMINAIRES ===
    run = True  # Booleen permetant au jeu de tourner
    clock = pg.time.Clock()  # Permet de limiter le framerate
    
    
    button_list_main_menu = create_button("Jouer", "Parametres", "Editeur de niveaux", "Quitter")
    button_list_settings = create_button("Plein Ecran", "Fenetré", "Retour")
    button_pause_list = create_button("Reprendre", "Menu principal")
    
    button_game_over = create_button("Menu principal")[0]
    text_game_over = Text("arial", "Vous êtes mort.", (180, 20, 20), (50, 50), (0, 50))
    text_map_generator = Text("arial", "Chargement", (180, 20, 20), (50, 50), (0, 100))
    
    tile_group = None
    goblin_group = None
    dropped_item_group = None
    text_group = None
    mob_cell_pos = None
    player = None
    inv_viewer = None
    camera = None 
    camera_gap = None
    cursor = None
    hud = None
    exit = None

    mode = "main_menu"
    is_map_editor = False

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
                    button_list_main_menu)
            
            case "settings":
                run, mode = settings_loop(
                    screen,
                    clock, 
                    run, 
                    mode, 
                    button_list_settings)
                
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
                    dropped_item_group,
                    mob_cell_pos,
                    camera_gap,
                    hud,
                    exit
                )

            case "inventory":
                WIDTH, HEIGHT = screen.get_size()
                run, mode = inventory_view_loop(
                    screen,
                    clock,
                    inv_viewer,
                    player
                )
                
            case "generate_level":
                if player is None : 
                    (mode,
                    tile_group,
                    goblin_group,
                    dropped_item_group,
                    text_group,
                    mob_cell_pos,
                    player, 
                    inv_viewer, 
                    camera, 
                    cursor,
                    hud,
                    exit) = level_generator_loop(screen, text_map_generator, dropped_item_group, player)
                    
                else :
                    (mode,
                    tile_group,
                    goblin_group,
                    dropped_item_group,
                    text_group,
                    mob_cell_pos,
                    exit) = level_generator_loop(screen, text_map_generator, dropped_item_group, player)
                
                player_px_pos = player.get_px_pos()
                camera_gap = (
                    (player_px_pos[0]//2, player_px_pos[1]//2)
                )  # Correspond au decalage total cause par la camera (en px)
            case "game_over":
                run, mode = game_over_loop(screen, clock, run, mode, button_game_over, text_game_over)
                player = None # Reset le joueur
                
            case "pause" :
                run, mode = pause_loop(screen, clock, run, mode, button_pause_list)
            
            case "level_editor":
                run = False
                is_map_editor = True
            
            case _ :
                run = False

    pg.quit()  # Ferme la fenetre si la boucle while s'arrete
    if is_map_editor :
        level_editor_loop()

if __name__ == "__main__":
    main()
