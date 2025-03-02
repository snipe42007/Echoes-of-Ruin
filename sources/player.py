# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg
import random as rd

from pathfinder import aStar
from status_effect import StatusEffectsHandler
from item import EquipableItem, Inventory
from counter import Counter
from text_handler import Text, TextHandler

class Player(pg.sprite.Sprite):
    
    # Variable de class
    # Permet de partager des variables entre TOUTES les instances de la class
    # Pour cela il faut faire <NomClass>.<variable> et non self.<variable>
    FPS = 60
    MAP = []
    zoom = 1

    def __init__(self, image, pos:tuple, size:tuple):
        super().__init__()
        
        # === Init ===

        self.base_image = image
        self.image = image
        self.rect = pg.rect.Rect(pos, size)
        self.current_cell_pos = (pos[0]//32, pos[1]//32)
        self.previous_cell_pos = self.current_cell_pos
        
        # === Pathfinder ===

        self.path = []       # Chemin vers cible
        self.temp_path = []  # Nouveau chemin stocké temporairement. Rend l'animation fluide
        self.is_moving = False  # Indique si le joueur bouge
        self.is_on_cell = True  # Verifie si le joueur est sur une celule ou entre 2
        self.end_pos = self.current_cell_pos     # Garde en memoire la position a atteindre

        # === Moving animation ===

        self.base_moving_time = 0.3  # En seconde
        self.counter = Counter(self.base_moving_time)
        self.dx, self.dy = 0, 0 # Correspond au decalage par frame pour l'animation de deplacements

        # === BASE STATS ===

        # Correspond aux stats avant que les items les changent
        self.dic_base_stats = {
            # --- Health ---
            "health":100,     # La vie du joueur
            # --- Defense ---
            "defense":0,
            # --- Movement speed ---
            "movement_speed":100, # Le nombre de point d'action utilises pour faire un deplacement
            # --- Attack ---
            "attack":50,       # L'ataque brut du mob
            "attack_range":2,
            "attack_speed":50, # Le nombre de point d'action utilises pour faire une ataque
            "penetration":0,
            # --- Dodge/Block ---
            "dodge_chance":0,
            "block_chance":0,
            # --- Precision ---
            "precision":0
        }

        # === STATS ===

        # Correspond aux stats apres que les items les changent
        self.dic_stats = {
            "health":self.dic_base_stats["health"],
            "defense":self.dic_base_stats["defense"],
            "movement_speed":self.dic_base_stats["movement_speed"],
            "attack":self.dic_base_stats["attack"],
            "attack_range":self.dic_base_stats["attack_range"],
            "attack_speed":self.dic_base_stats["attack_speed"],
            "penetration":self.dic_base_stats["penetration"],
            "dodge_chance":self.dic_base_stats["dodge_chance"],
            "block_chance":self.dic_base_stats["block_chance"],
            "precision":self.dic_base_stats["precision"]
        }
        self.is_attacking = False

        # === INVENTAIRE ET EFFETS===
        self.inventory = Inventory(10)
        self.effects = StatusEffectsHandler()
        self.dic_equiped_item = {
            "helmet" : None,
            "chestplate" : None,
            "gloves" : None,
            "pants" : None,
            "boots" : None,
            "necklace" : None,
            "ring" : None,
            "main_weapon" : None,
            "secondary_weapon" : None
            }
        
        # === TEXT ===
        self.text_list = TextHandler()
    
    
    # |||================|||
    # |||=== METHODES ===|||
    # |||================|||


    # ============
    # === ZOOM ===
    # ============

    def zoom_img(self):
        """Permet de changer la taille des images lors d'un zoom"""
        self.image = pg.transform.scale_by(self.base_image, Player.zoom)


    # =================================
    # === PATHFINDER ET DEPLACEMENT ===
    # =================================

    def find_path(self, mob_coordinates=[]):
        """Trouve le chemin le plus court entre la position du joueur et la cible"""
        var = aStar(Player.MAP, self.current_cell_pos, self.end_pos, mob_coordinates)
        if var is not None : # Si le chemin existe
            self.path = var[1:]
            return len(self.path) > 0
        else:
            return False

    # --- Getters ---
    def get_current_path(self):
        """Retourne le chemin actuel du joueur"""
        return self.path

    def get_pos(self):
        """Retourne la position du joueur (en px)"""
        return self.rect.topleft

    def get_current_cell(self):
        """Retourne la position du joueur (en celules)"""
        return self.current_cell_pos
    
    def get_is_moving(self):
        """Indique si le joueur bouge vers une autre celule"""
        return self.is_moving

    def get_stat(self, stat):
        return self.dic_stats[stat]

    # --- Setters ---
    def set_is_moving(self, booleen:bool):
        """Modifie la valeur du deplacement du joueur"""
        self.is_moving = booleen
    
    def set_end_pos(self, tuple:tuple):
        """Modifie la valeur de end_pos"""
        self.end_pos = tuple

    def set_stat(self, stat_name:str, stat_value:int):
        self.dic_stats[stat_name] = stat_value


    # =================================
    # === INTERACTION ENTRE ENTITES ===
    # =================================

    def get_raw_attack(self):
        return self.dic_stats["attack"]
    
    def get_range(self):
        return self.dic_stats["attack_range"]
    
    def get_is_alive(self):
        return self.dic_stats["health"] > 0
    
    def attack_a_mob(self, mob_pos:tuple):
        """Fait l'action d'ataquer.

        Retourne None si n'est pas a portee
        """
        if (
            abs(self.current_cell_pos[0] - mob_pos[0]) <= self.dic_stats["attack_range"] and
            abs(self.current_cell_pos[1] - mob_pos[1]) <= self.dic_stats["attack_range"]
            ):
            self.is_attacking = True
            self.is_moving = False
            return (self.dic_stats["attack"], self.dic_stats["penetration"], self.dic_stats["precision"])
        return None
    
    def take_damage(self, attack_data):
        """Aplique les degats brute.
        
        Retourne les degats reelement infliges"""
        raw_damage = attack_data[0]
        penetration = attack_data[1]
        precision = attack_data[2]
        # Arrete le joueur
        self.is_moving = False
        # Dodge
        rd_int = rd.randint(0, 99)
        if not rd_int < self.dic_stats["dodge_chance"] - precision:
            # Block
            rd_int = rd.randint(0, 99)
            if not rd_int < self.dic_stats["block_chance"] :
                # Applique les degats
                damage = -round(raw_damage - raw_damage*max(
                    (self.dic_stats["defense"] - penetration), 0)*0.01
                    )
                self.dic_stats["health"] += damage
                text = damage
            else:
                text = "Blocked"
        else:
            text = "Dodged"
        self.text_list.add_text(
                    Text(
                        "arial", str(text),
                        (255,0,0), (10,10), 
                        (self.current_cell_pos[0]*32 + 16, self.current_cell_pos[1]*32), 
                        movement=(0,-1.5), duration=1,
                        is_border=True, is_text_fadding=True
                        )
                    )
    

    # ============================
    # === INVENTORY ET EFFECTS ===
    # ============================

    # === INVENTORY ===
    
    # def add_item(self, item):
    #     """Ajoute l'item a l'inventaire s'il y a de la place.
        
    #     La fonction priorise le stackage et ajoute le reste dans une nouvelle case."""
        
    #     self.inventory.add_item(item)
        
    # def equipe_item(self, item_index):
    #     """Change les stats du joueur en fonction de l'item equipee"""
    #     # Recupere les infos de l'item dans l'inventaire
    #     item = self.get_item_with_index(item_index)
    #     item_type = item.get_equipement_type()
    #     # test si l'item est equipable
    #     if type(item) is EquipableItem :
    #         # test si l'emplacement est vide
    #         if self.dic_equiped_item[item_type] is None :
    #             # Ajoute l'item au dico dic_equiped_item
    #             # et calcule ses effets sur le joueur
    #             self.pop_item(item_index)
    #             self.dic_equiped_item[item_type] = item
    #             self.calculate_effects_item(item_type)
    #     #!!! DEBUGAGE !!!        
    #         else:
    #             print("error: emplacement pas libre")
    #     else:
    #         print("error: pas equipable")
            
    # def unequipe_item(self, item_type):
    #     """Change les stats du joueur en fonction de l'item equipee"""
    #     if self.dic_equiped_item[item_type] is not None :
    #         item = self.dic_equiped_item[item_type]
    #         self.calculate_effects_item(item_type, False)
    #         self.dic_equiped_item[item_type] = None
    #         self.add_item(item)
        
    # def remove_item(self, item_name:str):
    #     self.inventory.remove_item(item_name)
    
    # def pop_item(self, index:int):
    #     self.inventory.pop_item(index)
        
    # def search_item(self, item_name:str):
    #     return self.inventory.search(item_name)

    # def get_item_with_name(self, item_name:str) -> any:
    #     return self.inventory.get_item_with_name(item_name)
    
    # def get_item_with_index(self, index:int) -> any:
    #     """Retourn l'item avec l'indice passe en argument"""
    #     return self.inventory.inventory[index]

    # def change_index(self, previous_index:int, new_index:int):
    #     """Change la position d'un item dans l'inventaire."""
    #     self.inventory.change_index(previous_index, new_index)
        
    # def calculate_effects_item(self, item_type:int, is_adding_stat_to_player:bool=True):
    #     item = self.dic_equiped_item[item_type]
    #     if item is not None :
    #         if is_adding_stat_to_player :
    #             self.add_stat_to_player(item.get_all_stats())
    #         else:
    #             self.remove_stat_from_player(item.get_all_stats())
    
    # def add_stat_to_player(self, dictionary:dict):
    #     for key, value in dictionary.items():
    #                 self.dic_stats[key] = value + self.dic_stats[key]

    # def remove_stat_from_player(self, dictionary:dict):
    #     for key, value in dictionary.items():
    #                 self.dic_stats[key] = self.dic_stats[key] - value

    # ============
    # === DRAW ===
    # ============

    def draw(self, screen:pg.Surface):
        screen.blit(self.image, self.rect)
        


    # ==============
    # === UPDATE ===
    # ==============

    def update(
            self, deltatime:float, camera_gap:tuple,
            mob_coordinates:tuple, textgroup:pg.sprite.Group
            ):
        """Update la position du joueur"""

        # ======================
        # === A CHAQUE FRAME ===
        # ======================
        self.text_list.update(deltatime)
        textgroup.add(self.text_list.get_updatable_text())
        self.text_list.clear_updatable_text_list()

        action_points = 0 # Indique le nombre de tours qu'auront les mobs

        #  SI LE JOUEUR MEURT 
        if self.dic_stats["health"] <= 0:
            self.kill()

        # SI LE JOUEUR EST SUR UNE CELULE
        if self.is_on_cell :

            #  SI LE JOUEUR SE DEPLACE 
            if self.is_moving: # Si le joueur se deplace

                if self.find_path(mob_coordinates):  # S'il existe un chemin
                    self.current_cell_pos = self.path.pop(0)
                    self.is_on_cell = False
                    self.counter.start()
                    action_points += self.dic_stats["movement_speed"]

                else : # S'il n'y a pas de chemin
                    self.is_moving = False

                # SI LE JOUEUR ATAQUE 
            if self.is_attacking :
                self.is_attacking = False
                action_points += self.dic_stats["attack_speed"]

        # SI LE JOUEUR EST ENTRE 2 CELULES
        else : 
            if not self.counter.update(deltatime): # S'il est en train de bouger entre 2 celules

                    if self.current_cell_pos[0] - self.previous_cell_pos[0] != 0 :
                        self.dx += 32 / (
                            (self.current_cell_pos[0] - self.previous_cell_pos[0]) *
                             self.base_moving_time * Player.FPS
                            )
                    if self.current_cell_pos[1] - self.previous_cell_pos[1] != 0 :
                        self.dy += 32 / (
                            (self.current_cell_pos[1] - self.previous_cell_pos[1]) * 
                             self.base_moving_time * Player.FPS
                            )


            else: # Lorsqu'il arrive sur une cellule
                self.is_on_cell = True
                self.dx, self.dy = 0, 0
                self.previous_cell_pos = self.current_cell_pos

        # Update la position (px) du joueur
        self.rect.topleft = (
                        (self.previous_cell_pos[0]*32 + self.dx + camera_gap[0])*Player.zoom,
                        (self.previous_cell_pos[1]*32 + self.dy + camera_gap[1])*Player.zoom
                        )
        
        # =============================================================
        # === SI LE JOUEUR A FAIT UNE ACTION / SI UN TOUR EST PASSE ===
        # =============================================================
        if action_points > 0: 

            # Gere les effets de status
            for stats_dic in self.effects.update():
                self.add_stat_to_player(stats_dic)
            print(self.dic_stats["health"])


        # =========================================================
        # Retourne le nombre de tours que doivent executer les mobs
        return action_points
        