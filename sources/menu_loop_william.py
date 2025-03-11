import pygame as pg
import sys

from entity import Entity
from text_handler import Text
from button import Button

# Initialisation de pg
pg.init()

# Résolution de base (pour référence de dimension)
BASE_WIDTH = 640
BASE_HEIGHT = 360

# Taille de police de base
BASE_FONT_SIZE = 36

# Variable globale pour savoir si on est en plein écran
is_fullscreen = False

# Création initiale du mode d'affichage en mode fenêtré
screen = pg.display.set_mode((BASE_WIDTH, BASE_HEIGHT))
# Chargement et conversion de l'image de fond (optimisée pour le display courant)
original_background = pg.image.load("sources/assets/images/castle.png").convert()

# Police utilisée (initialement en mode fenêtré)
font = pg.font.Font(None, BASE_FONT_SIZE)

# Fonction pour changer la résolution et/ou passer en plein écran
def set_resolution(width, height, is_fullscreen=False):
    global screen, scaled_background, font
    if not is_fullscreen:
        is_fullscreen = True
        # Mode plein écran avec résolution native
        screen = pg.display.set_mode((0, 0), pg.FULLSCREEN)
        # Augmenter la taille de la police en mode plein écran (par exemple, +50%)
        font = pg.font.Font(None, int(BASE_FONT_SIZE * 1.5))
    else:
        is_fullscreen = False
        screen = pg.display.set_mode((width, height))
        # Rétablir la taille de la police de base en mode fenêtré
        font = pg.font.Font(None, BASE_FONT_SIZE)
    # Redimensionnement de l'image de fond selon la taille de la fenêtre
    current_size = screen.get_size()
    scaled_background = pg.transform.scale(original_background, current_size)

# Application de la résolution initiale en mode fenêtré
set_resolution(BASE_WIDTH, BASE_HEIGHT)

# Variables globales pour gérer l'état du menu
current_state = "main_menu"

# Couleurs utilisées
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (169, 169, 169)
HOVER_COLOR = (200, 200, 200)  # Couleur lors du survol

# Opacité de base pour les boutons (valeur alpha entre 0 et 255)
BUTTON_ALPHA = 220  # Légèrement transparent

# Fonction pour dessiner du texte centré sur une surface
def draw_text(text, font, color, surface, x, y):
    textobj = font.render(text, True, color)
    textrect = textobj.get_rect(center=(x, y))
    surface.blit(textobj, textrect)

# Fonction pour dessiner un bouton amélioré avec ombre, coins arrondis et bordure
def draw_fancy_button(rect, base_color, scale_x, scale_y, hover=False):
    # Paramètres de l'ombre et du style
    shadow_offset = int(5 * scale_x)
    border_radius = int(10 * scale_x)
    border_width = int(2 * scale_x)
    
    # Couleur de survol ou couleur de base
    color = HOVER_COLOR if hover else base_color
    
    # Créer une surface pour le bouton avec gestion de l'alpha
    button_surface = pg.Surface((rect.width, rect.height), pg.SRCALPHA)
    
    # Dessiner l'ombre en premier (sur la surface principale)
    shadow_rect = rect.copy()
    shadow_rect.x += shadow_offset
    shadow_rect.y += shadow_offset
    shadow_color = (0, 0, 0, 100)  # Ombre noire semi-transparente
    pg.draw.rect(screen, shadow_color, shadow_rect, border_radius=border_radius)
    
    # Sur la surface du bouton, dessiner le bouton avec coins arrondis
    # Remplissage avec opacité
    fill_color = (color[0], color[1], color[2], BUTTON_ALPHA)
    pg.draw.rect(button_surface, fill_color, button_surface.get_rect(), border_radius=border_radius)
    
    # Ajouter une bordure plus foncée pour le contour
    pg.draw.rect(button_surface, BLACK, button_surface.get_rect(), width=border_width, border_radius=border_radius)
    
    # Blitter (dessiner) le bouton sur l'écran
    screen.blit(button_surface, (rect.x, rect.y))

# Liste des options de résolution, incluant le mode plein écran
res_options = [
    {"label": "640x360", "width": 640, "height": 360, "fullscreen": False},
    {"label": "800x600", "width": 800, "height": 600, "fullscreen": False},
    {"label": "1024x768", "width": 1024, "height": 768, "fullscreen": False},
    {"label": "Fullscreen", "width": None, "height": None, "fullscreen": True}
]

# Boucle principale du jeu
def menu_loop(screen, clock, run, mode, is_window_fullscreen):
    
    clock.tick(Entity.FPS)
    current_state
    # Récupération des dimensions actuelles de la fenêtre
    screen_width, screen_height = screen.get_size()
    # Calcul des facteurs d'échelle pour adapter la taille des boutons
    scale_x = screen_width / BASE_WIDTH
    scale_y = screen_height / BASE_HEIGHT

    # Récupération de la position de la souris pour gérer le survol
    mouse_pos = pg.mouse.get_pos()

    # Gestion des événements (fermeture, clics, etc.)
    for event in pg.event.get():
        if event.type == pg.QUIT:
            run = False
        if event.type == pg.MOUSEBUTTONDOWN:
            # Dans le menu principal
            if current_state == "main_menu":
                if button_play.collidepoint(event.pos):
                    mode = "game"
                elif button_settings.collidepoint(event.pos):
                    current_state = "settings_menu"
                elif button_quit.collidepoint(event.pos):
                    run = False
            # Dans le menu des paramètres
            elif current_state == "settings_menu":
                if button_back.collidepoint(event.pos):
                    current_state = "main_menu"
                for i, option in enumerate(res_options):
                    if button_res[i].collidepoint(event.pos):
                        if option["fullscreen"]:
                            set_resolution(0, 0, fullscreen=True)
                        else:
                            set_resolution(option["width"], option["height"], fullscreen=False)
    
    # Affichage de l'image de fond redimensionnée
    screen.blit(scaled_background, (0, 0))

    # --- Affichage selon l'état du menu ---
    # Définir une marge à gauche adaptée à la résolution
    left_margin = int(50 * scale_x)

    if current_state == "main_menu":
        # Taille des boutons de base
        base_button_width = 150
        base_button_height = 60
        # Calcul des dimensions adaptatives
        button_width = int(base_button_width * scale_x)
        button_height = int(base_button_height * scale_y)

        # Positionnement des boutons : alignés à gauche
        button_play = pg.Rect(
            left_margin,
            int((BASE_HEIGHT // 3 - base_button_height // 2) * scale_y),
            button_width, button_height
        )
        button_settings = pg.Rect(
            left_margin,
            int((BASE_HEIGHT // 2 - base_button_height // 2) * scale_y),
            button_width, button_height
        )
        button_quit = pg.Rect(
            left_margin,
            int((2 * BASE_HEIGHT // 3 - base_button_height // 2) * scale_y),
            button_width, button_height
        )
        
        # Liste des boutons et leur texte associé
        buttons = [(button_play, "Play"), (button_settings, "Settings"), (button_quit, "Quit")]
        
        # Dessin des boutons avec le style « fancy »
        for button, text in buttons:
            hover = button.collidepoint(mouse_pos)
            draw_fancy_button(button, GRAY, scale_x, scale_y, hover)
            draw_text(text, font, BLACK, screen, button.centerx, button.centery)
    
    elif current_state == "settings_menu":
        # Taille des boutons de base pour les options de résolution
        base_button_width = 200
        base_button_height = 50
        # Calcul adaptatif
        button_width = int(base_button_width * scale_x)
        button_height = int(base_button_height * scale_y)
        # Pour le menu des paramètres, on réduit la marge en haut
        start_y = int(50 * scale_y)
        button_res = []
        # Création et affichage des boutons pour chaque option de résolution
        for i, option in enumerate(res_options):
            button = pg.Rect(
                left_margin,
                start_y + i * (button_height + int(10 * scale_y)),
                button_width, button_height
            )
            button_res.append(button)
            hover = button.collidepoint(mouse_pos)
            draw_fancy_button(button, GRAY, scale_x, scale_y, hover)
            draw_text(option["label"], font, BLACK, screen, button.centerx, button.centery)
        
        # Bouton "Back" pour revenir au menu principal
        button_back = pg.Rect(
            left_margin,
            start_y + len(res_options) * (button_height + int(10 * scale_y)),
            button_width, button_height
        )
        hover = button_back.collidepoint(mouse_pos)
        draw_fancy_button(button_back, GRAY, scale_x, scale_y, hover)
        draw_text("Back", font, BLACK, screen, button_back.centerx, button_back.centery)

    # Actualisation de l'affichage
    pg.display.flip()
    return run, mode, is_window_fullscreen
