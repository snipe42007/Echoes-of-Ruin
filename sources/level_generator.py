# Echoes of Ruin
# Rhein, Corbeil, Magnaudeix, Godin
import pygame as pg
import random as rd

from template import get_random_list_of_templates
from usefull_fonctions import image_loader, csv_to_list
from item import DropedItem, EquipableItem, ConsumableItem, StatusEffect
from map_generator import map_generator
from goblin import Goblin
from entity import Entity
from spawn import get_all_spawn_pos, get_random_spawn_pos
from player import Player
from inventory_loop import InventoryViewer
from cursor import CellSelector
from camera import Camera
from hud import HUD
from exit import Exit



def generate_items(dropped_item_group, all_spawn_cell_pos):
    nb_item = rd.randint(10, 15)
    PATH = "sources/assets/images/items/"
    item_list = []
    # Ajout des équipements à la liste d'items depuis le fichier csv et
    # création des stats des equipements sous forme de dictionnaire
    item_list.append(csv_to_list("sources/data/items/equipements.csv"))
    str_transform(item_list[0], 4, True)
    
    # Ajout des consommables à la liste d'items depuis le fichier csv 
    # et création d'une liste des effets du consommable
    # et d'un dico des stats des effets
    item_list.append(csv_to_list("sources/data/items/consumables.csv"))
    str_transform(item_list[1], 5)
    str_transform(item_list[1], 6, True)
    
    for _ in range(nb_item):
        item_type = rd.randint(0, 1)

        item_choice = rd.choice(item_list[item_type])
        match item_type:
            case 0:
                dropped_item_group.add(
                    DropedItem(
                        EquipableItem(
                            item_choice[0],
                            image_loader(PATH + item_choice[1]),
                            item_choice[2],
                            int(item_choice[3]),
                            item_choice[4]
                        ),
                        get_random_spawn_pos(all_spawn_cell_pos),
                    )
                )
            case 1:
                dropped_item_group.add(
                    DropedItem(
                        ConsumableItem(
                            item_choice[0],
                            image_loader(PATH + item_choice[1]),
                            int(item_choice[2]),
                            int(item_choice[3]),
                            int(item_choice[4]),
                            [
                                StatusEffect(effect[0], int(effect[1]), int(effect[2]), {effect[3]:int(item_choice[6][effect[3]])})
                                for effect in item_choice[5]
                            ],
                        ),
                        get_random_spawn_pos(all_spawn_cell_pos),
                    )
                )


def str_transform(item_list, stats_position, is_to_dict=False):
    """ Change les stats des items de str à dict afin de les utilisers dans la 

    Args:
        item_list (list): liste des items dont il faut changer les stats en dictionnaire
        stats_position (int): position des stats dans la liste que constitu chaque item
        is_to_dict (bool, optional): True si on veut transformer le résultat en dictionnaire. Defaults to False
    """
    # Parcours la liste des items
    for item in item_list:
        item[stats_position] = item[stats_position].split("/")
        
        # Parcours les stats de l'item
        for i in range(len(item[stats_position])):
            item[stats_position][i] = item[stats_position][i].split(".")
            item[stats_position][i][1] = int(item[stats_position][i][1])

        # Pour transformer les stats en dictionnaire
        if is_to_dict:
            item[stats_position] = dict(item[stats_position])
            

def generate_map(tile_group):
# Listes des templates

    templates_list = get_random_list_of_templates(rd.randint(5,8))
    print(len(templates_list))

    # === GENERE LA MAP ET LES COULOIRS ===
    map = map_generator(templates_list, tile_group)  # Map principale
    all_spawn_pos = get_all_spawn_pos(map)

    Entity.MAP = map

    return all_spawn_pos



def generate_goblin(goblin_group, all_spawn_cell_pos, mob_cell_pos):
    nb_goblin = rd.randint(4,8)
    GOBLIN_IMG = image_loader("sources/assets/images/entity/goblin.png")
    for _ in range(nb_goblin):
        goblin = Goblin(GOBLIN_IMG, get_random_spawn_pos(all_spawn_cell_pos), (32, 32))
        goblin_group.add(goblin)
        mob_cell_pos.append(goblin.get_current_cell())
    
        
def generate_level(screen):
    
    #exit = Exit(D_DAGGER, get_random_spawn_pos(all_spawn_cell_pos))
    # === GENERE LE PLAYER ===
    
    
    tile_group = pg.sprite.Group()
    goblin_group = pg.sprite.Group()
    droped_item_group = pg.sprite.Group()
    text_group = pg.sprite.Group()
    mob_cell_pos = []
    
    all_spawn_cell_pos = generate_map(tile_group)
    generate_goblin(goblin_group, all_spawn_cell_pos, mob_cell_pos)
    
    
    
    return tile_group, goblin_group, droped_item_group, text_group, mob_cell_pos, all_spawn_cell_pos



def level_generator_loop(screen:pg.Surface, text, dropped_item_group, player):
    
    # === AFFICHAGE ===
    screen.fill("black")
    text.rect.x = screen.get_width()//2 - text.rect.width//2
    text.draw(screen)
    pg.display.update()
    
    tile_group, goblin_group, dropped_item_group, text_group, mob_cell_pos, all_spawn_cell_pos = generate_level(screen)
    
    generate_items(dropped_item_group, all_spawn_cell_pos)
    
    PLAYER_IMG = image_loader("sources/assets/images/entity/player.png")
    exit = Exit(PLAYER_IMG, get_random_spawn_pos(all_spawn_cell_pos))
    
    if player is None :
        
        # Images
        PLAYER_IMG = image_loader("sources/assets/images/entity/player.png")
        BLUE_CELL_SELECTOR = image_loader("sources/assets/images/usefull/select_cell_blue.png")
        RED_CELL_SELECTOR = image_loader("sources/assets/images/usefull/select_cell_red.png")

        player = Player(PLAYER_IMG, get_random_spawn_pos(all_spawn_cell_pos))
        inv_viewer = InventoryViewer(player.inventory, screen.get_size())
        
        # === GENERE LA CAMERA ===
        camera = Camera()
        
        # === GENERE LE CURSEUR ===
        cursor = CellSelector(BLUE_CELL_SELECTOR, RED_CELL_SELECTOR, (0, 0))
        cursor.set_alpha(100)
        
        hud = HUD(5, 5, (150, 18))
        
        return ("game",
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
                exit)
    player.current_cell_pos = get_random_spawn_pos(all_spawn_cell_pos)
    player.end_pos = player.current_cell_pos
    return ("game",
            tile_group,
            goblin_group,
            dropped_item_group,
            text_group,
            mob_cell_pos,
            exit)