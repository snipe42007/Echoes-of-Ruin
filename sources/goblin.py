# ======================
# === INITIALISATION ===
# ======================

import pygame as pg
import random as rd

from pathfinder import aStar
from counter import Counter


class Goblin(pg.sprite.Sprite):

    # Variable de class
    # Permet de partager des variables entre TOUTES les instances de la class
    # Pour cela il faut faire <NomClass>.<variable> et non self.<variable>
    # On peut modifier la variable en dehors de la class (ex: dans le main)

    FPS = 60
    MAP = None # Evite de passer la MAP a chaque frame et chaque instance
    zoom = 1 # Indique le multiplicateur de taille/position

    def __init__(self, image, pos, size):
        super().__init__()
        self.image = image
        self.base_image = self.image
        self.rect = pg.rect.Rect(pos, size)
        self.current_cell_pos = pos[0]//32, pos[1]//32
        self.previous_cell_pos = self.current_cell_pos

        # --- Pathfinder --- 
        self.path = []       # Chemin vers cible
        self.is_on_cell = True  # Verifie si le mob est sur une celule ou entre 2

        # --- Moving animation ---
        self.base_moving_time = 0.3
        self.counter = Counter(self.base_moving_time)
        self.dx, self.dy = 0, 0 # Correspond au decalage par frame pour l'animation de deplacements

        # --- Point d'action du mob ---
        self.action_points = 0       # Indique le nbr de point d'action du mob

        # === STATS ===
        # Correspond aux stats apres que les items les changent
        # --- Health ---
        self.health = 100   # La vie du mob
        self.is_alive = True # S'il est en vie
        # --- Defense ---
        self.defense = 0
        # --- Movement speed ---
        self.movement_speed = 100     # Le nombre de point d'action utilises pour faire un deplacement
        # --- Attack ---
        self.attack = 25    # L'ataque du mob
        self.attack_range = 1  # Portee de l'ataque ( en celules )
        self.attack_speed = 100  # Le nombre de point d'action utilises pour faire une ataque
        self.penetration = 50
        # --- Dodge/Block ---
        self.dodge_chance = 0
        self.block_chance = 0
        # --- Precision ---
        self.precision = 0
    # ================
    # === METHODES ===
    # ================
    
    # --- Image ---
    def zoom_img(self):
        """Permet de changer la taille des images lors d'un zoom"""
        self.image = pg.transform.scale(self.base_image, (32*Goblin.zoom, 32*Goblin.zoom))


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
        # Dodge
        rd_int = rd.randint(0, 99)
        if not rd_int < self.dodge_chance - precision:
            # Block
            rd_int = rd.randint(0, 99)
            if not rd_int < self.block_chance :
                # Applique les degats
                damage = -round(raw_damage - raw_damage*max((self.defense - penetration), 0)*0.01)
                self.health += damage
                return damage
            return "Blocked"
        return "Dodged"


    # === UPDATE ===
    
    def update(self, deltatime, camera_gap, player_current_cell, action_points, mob_coordinates):
        """Update le mob"""

        value_to_return = None
        damage_to_player = None
        self.action_points += action_points

        # SI LE MOB MEURT
        if self.health <= 0:
            self.is_alive = False
            return self.previous_cell_pos, (self.kill(), self.penetration, self.precision)
        
        if self.is_on_cell : # S'il est sur une celule
            # Si le mob peut ataquer
            if (abs(player_current_cell[0] - self.current_cell_pos[0]) <= self.attack_range and
                abs(player_current_cell[1] - self.current_cell_pos[1]) <= self.attack_range
                ): # Si le joueur est a portee
                if self.action_points >= self.attack_speed : # Si le mob a assez de point d'action
                    damage_to_player = self.attack
                    self.action_points -= self.attack_speed

            # Si le mob n'est pas a portee d'attaque
            else :# S'il peut bouger
                is_a_valid_path = self.find_path(player_current_cell, mob_coordinates)
                if ( is_a_valid_path and
                    self.action_points >= self.movement_speed):  # S'il existe un chemin
                    self.current_cell_pos = self.path.pop(0)
                    value_to_return = self.previous_cell_pos
                    self.is_on_cell = False
                    self.counter.start()
                    self.action_points -= self.movement_speed

                elif not is_a_valid_path : # S'il n'y a pas de chemin
                    self.action_points = 0
                        
        else : # S'il n'est pas sur une celule
            if not self.counter.update(deltatime): # S'il est en train de bouger entre 2 celules

                if self.current_cell_pos[0] - self.previous_cell_pos[0] != 0 :
                    self.dx += 32 / (
                        (self.current_cell_pos[0] - self.previous_cell_pos[0]) *
                            self.base_moving_time * Goblin.FPS
                        )
                if self.current_cell_pos[1] - self.previous_cell_pos[1] != 0 :
                    self.dy += 32 / (
                        (self.current_cell_pos[1] - self.previous_cell_pos[1]) *
                            self.base_moving_time * Goblin.FPS
                        )
            else: # Lorsqu'il arrive sur une cellule
                self.is_on_cell = True
                self.dx, self.dy = 0, 0
                self.previous_cell_pos = self.current_cell_pos

        # Update la position (px) du mob
        self.rect.topleft = (
                        (self.previous_cell_pos[0]*32 + self.dx + camera_gap[0])*Goblin.zoom,
                        (self.previous_cell_pos[1]*32 + self.dy + camera_gap[1])*Goblin.zoom
                        )
        # Retourne la valeur de la celule precedente pour qu'elle soit suprimee de mob_coordinates
        return value_to_return, (damage_to_player, self.penetration, self.precision)