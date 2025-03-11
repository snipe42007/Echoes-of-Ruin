# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg
import random as rd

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
from button import Button
from text_handler import Text
from tile import *
from spawn import get_all_spawn_pos, get_random_spawn_pos


# =====================
# === SPRITE GROUPS ===
# =====================


def generate_map(tile_group):
# Listes des templates

    templates_list = get_random_list_of_templates(rd.randint(3,6))
    print(len(templates_list))

    # === GENERE LA MAP ET LES COULOIRS ===
    map = map_generator(templates_list, tile_group)  # Map principale
    all_spawn_pos = get_all_spawn_pos(map)

    Entity.MAP = map

    return all_spawn_pos



def generate_goblin(goblin_group, all_spawn_cell_pos, mob_cell_pos):
    nb_goblin = rd.randint(4,8)
    GOBLIN_IMG = image_loader("sources/assets/images/debug/debug_entity/goblin.png")
    for _ in range(nb_goblin):
        goblin = Goblin(GOBLIN_IMG, get_random_spawn_pos(all_spawn_cell_pos), (32, 32))
        goblin_group.add(goblin)
        mob_cell_pos.append(goblin.get_current_cell())
    
        
def generate_level():
    
    tile_group = pg.sprite.Group()
    goblin_group = pg.sprite.Group()
    droped_item_group = pg.sprite.Group()
    text_group = pg.sprite.Group()
    mob_cell_pos = []
    
    generate_goblin(goblin_group,generate_map(tile_group), mob_cell_pos)
    
def create_button(*text):
    list_button = []
    print(text)
    for txt in text:
        print(txt)
        list_button.append(Button(100, 400, (200, 100),
                                Text(
                                "arial", txt, (0,0,0), (40,40), (100, 50)
                                )
                                , (100,100,100)
                                )
                           )
    return list_button