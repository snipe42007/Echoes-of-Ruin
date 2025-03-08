# ======================
# === INITIALISATION ===
# ======================

import pygame as pg
import random as rd

from pathfinder import aStar
from text_handler import TextHandler, Text
from status_effect import StatusEffectsHandler
from usefull_fonctions import scale_by
from counter import Counter
from entity import Entity

class Enemy(pg.sprite.Sprite,Entity):

    def __init__(self):
        super().__init__()


class Goblin(Enemy):

    # Variable de class
    # Permet de partager des variables entre TOUTES les instances de la class
    # Pour cela il faut faire <NomClass>.<variable> et non self.<variable>
    # On peut modifier la variable en dehors de la class (ex: dans le main)


    def __init__(self, image, cell_pos, size):
        super().__init__()

        print(Goblin.screen_ratio)

        # === Init ===
        self.image = image
        self.base_image = self.image
        self.rect = pg.rect.Rect(cell_pos, size)
        self.current_cell_pos = cell_pos[0], cell_pos[1]
        self.previous_cell_pos = self.current_cell_pos

        # === Pathfinder ===
        self.path = []       # Chemin vers cible
        self.is_on_cell = True  # Verifie si le mob est sur une celule ou entre 2

        # === Moving animation ===
        self.base_moving_time = 0.3
        self.counter = Counter(self.base_moving_time)
        self.dx, self.dy = 0, 0 # Correspond au decalage par frame pour l'animation de deplacements
        self.animation_speed_multiplier = 1  # Accelere l'animation quand le mob est plus rapide

        # === Point d'action du mob ===
        self.action_points = 0       # Indique le nbr de point d'action du mob
        self.is_alive = True # S'il est en vie
        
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
            "attack":25,       # L'ataque brut du mob
            "attack_range":1,
            "attack_speed":100, # Le nombre de point d'action utilises pour faire une ataque
            "penetration":50,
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

        # === EFFETS===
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


    # ================
    # === METHODES ===
    # ================

    # --- Path ---
    def get_current_path(self):
        """Retourne le chemin actuel du mob.
        Retourne la position du mob si le chemin est vide"""
        if self.path != []:
            return self.path
        return [self.current_cell_pos]
    
    def find_path(self, end_pos, mob_coordinates=[]) -> bool :
        """Trouve le chemin le plus court entre la position du goblin et la cible"""
        var = aStar(Goblin.MAP, self.current_cell_pos, end_pos, mob_coordinates)
        if var is not None : # Si le chemin existe
            self.path = var[1:-1]
            return len(self.path) > 0
        else:
            return False


    # --- Position/Deplacement --- 
    def get_pos(self):
        """Retourne la position du mob (en px)"""
        return self.rect.topleft

    def get_current_cell(self):
        """Retourne la position du mob (en celules)"""
        return self.current_cell_pos

    def get_previous_cell(self):
        """Retourne la position precedente du mob (en celules)"""
        return self.previous_cell_pos

    def get_is_on_cell(self):
        """Indique si le mob bouge vers une autre celule"""
        return self.is_on_cell

    def stop_moving(self):
        """Arrete le deplacement du mob"""
        self.is_moving = False


    # --- Combat ---
    def get_health(self):
        return self.health
    
    def get_is_alive(self):
        return self.is_alive
    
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


    # ==============
    # === UPDATE ===
    # ==============
    
    def update(self, deltatime, camera_gap, player_current_cell, action_points, mob_coordinates, textgroup:pg.sprite.Group=None):
        """Update le mob"""

        # ======================
        # === A CHAQUE FRAME ===
        # ======================
        self.text_list.update(deltatime)
        textgroup.add(self.text_list.get_updatable_text())
        self.text_list.clear_updatable_text_list()

        value_to_return = None
        damage_to_player = None
        self.action_points += action_points

        # SI LE MOB MEURT
        if self.dic_stats["health"] <= 0:
            self.is_alive = False
            return self.previous_cell_pos, (self.kill(), self.dic_stats["penetration"], self.dic_stats["precision"])
        
        # S'IL EST SUR UNE CELLULE
        if self.is_on_cell : 
            # Si le mob peut ataquer
            if (abs(player_current_cell[0] - self.current_cell_pos[0]) <= self.dic_stats["attack_range"] and
                abs(player_current_cell[1] - self.current_cell_pos[1]) <= self.dic_stats["attack_range"]
                ): # Si le joueur est a portee
                if self.action_points >= self.dic_stats["attack_speed"] : # Si le mob a assez de point d'action
                    damage_to_player = self.dic_stats["attack"]
                    self.action_points -= self.dic_stats["attack_speed"]

            # Si le mob n'est pas a portee d'attaque
            else :# S'il peut bouger
                is_a_valid_path = self.find_path(player_current_cell, mob_coordinates)
                if ( is_a_valid_path and
                    self.action_points >= self.dic_stats["movement_speed"]):  # S'il existe un chemin
                    self.current_cell_pos = self.path.pop(0)
                    value_to_return = self.previous_cell_pos
                    self.is_on_cell = False
                    self.animation_speed_multiplier = self.action_points//self.dic_stats["movement_speed"]
                    self.action_points -= self.dic_stats["movement_speed"]
                    self.counter.start()
                    
                elif not is_a_valid_path : # S'il n'y a pas de chemin
                    self.action_points = 0
        
        # S'IL N'EST PAS SUR UNE CELLULE
        else :
            if not self.counter.update(
                deltatime * self.animation_speed_multiplier
                ): # S'il est en train de bouger entre 2 celules

                if self.current_cell_pos[0] - self.previous_cell_pos[0] != 0 :
                    self.dx += (32 * self.animation_speed_multiplier) / (
                        (self.current_cell_pos[0] - self.previous_cell_pos[0]) *
                        self.base_moving_time * Goblin.FPS 
                        )
                if self.current_cell_pos[1] - self.previous_cell_pos[1] != 0 :
                    self.dy += (32 * self.animation_speed_multiplier) / (
                        (self.current_cell_pos[1] - self.previous_cell_pos[1]) *
                        self.base_moving_time * Goblin.FPS 
                        )
            else: # Lorsqu'il arrive sur une cellule
                self.is_on_cell = True
                self.dx, self.dy = 0, 0
                self.previous_cell_pos = self.current_cell_pos

        # Update la position (px) du mob
        self.rect.topleft = (
                        (self.previous_cell_pos[0]*32 + self.dx + camera_gap[0])*Entity.zoom,
                        (self.previous_cell_pos[1]*32 + self.dy + camera_gap[1])*Entity.zoom
                        )
        # Retourne la valeur de la celule precedente pour qu'elle soit suprimee de mob_coordinates
        return value_to_return, (damage_to_player, self.dic_stats["penetration"], self.dic_stats["precision"])