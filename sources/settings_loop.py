import pygame as pg

from entity import Entity
from text_handler import Text
from button import Button, ClickableObject
from usefull_fonctions import change_display

pg.init()




# Boucle principale du jeu
def settings_loop(screen:pg.Surface, clock, run, mode, button_play:Button, button_settings:Button, button_quit:Button):
    
    clock.tick(Entity.FPS)
    # Récupération des dimensions actuelles de la fenêtre
    screen_width, screen_height = screen.get_size()

    button_list = [button_settings, button_play, button_quit]
    
    
    for button in button_list:
        button.rect.x = screen_width // 2 - button.rect.width //2
        button.resize((button.rect.width, button.rect.height))

    # Gestion des événements (fermeture, clics, etc.)
    ClickableObject.mouse_px_pos = pg.mouse.get_pos()
    
    for event in pg.event.get():
        if event.type == pg.QUIT:
            run = False
        if event.type == pg.MOUSEBUTTONDOWN:
            if event.button == 1:  # Clic Gauche
                ClickableObject.is_m1_pressed = True
            if event.button == 3:  # Clic Gauche
                ClickableObject.is_m3_pressed = True

        if event.type == pg.MOUSEBUTTONUP:
            if event.button == 1:  # Clic Gauche
                ClickableObject.is_m1_pressed = False
            if event.button == 3:  # Clic Gauche
                ClickableObject.is_m3_pressed = False
    
        if button_play.update():
            mode = "game"
        if button_settings.update():
            mode = "settings"
        if button_quit.update():
            mode = "main_menu"
    
    # Actualisation de l'affichage
    screen.fill("black")
    for button in button_list:
        button.draw(screen)
    
    pg.display.flip()
    return run, mode
