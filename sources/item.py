# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg

from text_handler import Text
from status_effect import StatusEffect
from entity import Entity
from usefull_fonctions import scale_by


# === DISCLAIMER ===
# Voici les nom des stats du joueur et des mobs :

    # "health"           # La vie du joueur

    # "defense"          # A quel point les degats sont diminue 
    # "penetration"      # Diminue la defense lors d'une attaque

    # "movement_speed"   # Le nombre de point d'action utilises pour faire un deplacement

    # "attack"           # L'ataque brut du mob
    # "attack_range"     # La portee de l'attaque
    # "attack_speed"     # Le nombre de point d'action utilises pour faire une ataque
    
    # "dodge_chance"     # La chance d'esquiver
    # "precision"        # Diminue la chance d'esquiver 

    # "block_chance"     # La chance de bloquer une attaque, plus fort que l'esquive car ne peut pas etre diminuee

# Et voici les emplacements ou peuvent etre equipee les EquipableItem
    # "helmet"              # Casque
    # "chestplate"          # Corps
    # "pants"               # Pentalons
    # "boots"               # Bottes
    # "necklace"            # Collier
    # "ring"                # Anneau
    # "main_weapon"         # Arme principale
    # "secondary_weapon"    # Arme secondaire
    # "accessory"           # Accessoires (ce qui rentre pas dans les autres categories)

class Item():


    def __init__(
            self, name:str, image:pg.Surface, quantity:int, 
            max_quantity:int, is_stackable:bool, dic_stats={}
            ):
        self.name = name
        self.image = image
        self.quantity = quantity
        self.max_quantity = max_quantity
        self.is_stackable = is_stackable
        self.stats = dic_stats

    def add_quantity(self, value:int) -> int:
        """Ajoute la quantite indiquee a la quantite de l'item.
        
        Retourne le reste si la quantite est trop grande"""
        if self.is_stackable:
            if self.max_quantity >= self.quantity + value :
                self.quantity += value
                return 0 
            else:
                value = value - (self.max_quantity - self.quantity)
                self.quantity = self.max_quantity
        return value
        
    def remove_quantity(self, value:int) -> tuple:
        """Enleve la quantite indiquee a la quantite de l'item.
        
        Retourne le reste si la quantite est trop grande"""
        if self.quantity - value >= 0 :
            self.quantity -= value
            result = (Item(
                    self.name, value, self.max_quantity,
                    self.is_stackable, self.stats),
                   0)
        else:
            value = abs(self.quantity - value)
            result = (Item(
                    self.name, self.quantity, self.max_quantity,
                    self.is_stackable, self.stats),
                   value)
            self.quantity = 0
        return result

    def update(self, *args, **kwargs):
        pass

    def __eq__(self, other):
        if type(other) is type(self) :
            return self.name == other.name and self.stats == other.stats
        return False

    def __repr__(self):
        return self.name
    
    def __str__(self):
        return str((self.name, self.quantity, self.max_quantity, self.is_stackable, self.stats))




class ConsumableItem(Item):
    
    def __init__(
                self, name:str, image:pg.Surface, quantity:int, max_quantity:int,
                is_stackable:bool, effects, **kwargs
                ):
        super().__init__(
                        name, image, quantity, 
                        max_quantity, is_stackable, kwargs
                        )
        self.effects_list = effects
        
    def use(self):
        """Utilise l'item et retourne les effets qu'il produit"""
        self.quantity -= 1
        return [effect.copy() for effect in self.effects_list]




class EquipableItem(Item):
    
    def __init__(
            self, name:str, image:pg.Surface, equipement_type:str,
            is_weapon_two_handed:bool=False,**kwargs
            ):
        # equipement_type est le type de l'item ( chestplate, helmet, main_weapon...)
        # Utile pour savoir ou l'equiper
        super().__init__(name, image, 1, 1, False, kwargs)

        self.equipement_type = equipement_type
        self.is_weapon_two_handed = is_weapon_two_handed
        self.is_equiped = False

    def get_is_weapon_two_handed(self): # Work In Progress (WIP)
        return self.is_weapon_two_handed
    
    def get_equipement_type(self):
        """Retourne le type (helmet, chestplate, main_weapon...) 
        de l'equipement"""
        return self.equipement_type
    




class Inventory():
    """Inventaire fait d'une liste contenant des Items."""

    def __init__(self, item_list_size):
        
        self.item_list_size = item_list_size
        self.item_list = []

        self.effect_list = []

        self.dic_equiped_item = {
            "helmet" : None,
            "chestplate" : None,
            "pants" : None,
            "boots" : None,
            "necklace" : None,
            "ring" : None,
            "main_weapon" : None,
            "secondary_weapon" : None,
            "accessory" : None
            }

        self.is_changed = False

    # === INVENTORY ===
    def add_item(self, item:Item) -> Item|None:
        """Ajoute l'item a l'inventaire s'il y a de la place.
        
        La fonction priorise le stackage et ajoute le reste dans une nouvelle case."""
        if item.is_stackable:
            if self.stack_items(item).quantity > 0 :
                if len(self.item_list) < self.item_list_size :
                    self.item_list.append(item)
                else:
                    self.update()
                    return item
        elif len(self.item_list) < self.item_list_size :
            self.item_list.append(item)
        self.update()

    def stack_items(self, item_to_stack:Item) -> Item:
        """Ajoute l'item au stock deja present"""

        for item in self.item_list :
            item:Item
            if item == item_to_stack :
                item_to_stack.quantity = item.add_quantity(item_to_stack.quantity)
            if item_to_stack.quantity <= 0 :
                return item_to_stack
        return item_to_stack

    def remove_item(self, item_name, quantity=1) -> None|Item :
        """Enleve """
        
        new_item = []
        for item in self.item_list[::-1] :
            item:Item
            if item.name == item_name:
                result = item.remove_quantity(quantity)
                new_item.append(result[0])
                quantity = result[1]
            if quantity <= 0 :
                self.update()
                return new_item
        self.update()
        return new_item

    def search(self, item:Item) -> bool :
        """Recherche si un item avec ce nom est dans l'inventaire."""
        for i in range(len(self.item_list)):
            if self.item_list[i] == item :
                return True
        return False

    def get_item_with_name(self, item_name:int) -> any:
        """Retourn le premier item avec le nom passe en argument"""
        for i in range(len(self.item_list)):
            if self.item_list[i].name == item_name :
                return self.item_list[i]

    def change_index(self, previous_index:int, new_index:int):
        """Change la position d'un item dans l'inventaire."""
        self.item_list.insert(new_index, self.item_list[previous_index])
        self.item_list.pop(previous_index + 1)
        self.update()

    
    # === EQUIPEMENT ===

    def equipe_item(self, item_index):
        """Change les stats du joueur en fonction de l'item equipee"""
        # Recupere les infos de l'item dans l'inventaire
        item:EquipableItem = self.item_list[item_index]
        # test si l'item est equipable
        if type(item) is EquipableItem :
            item_equpmt_type = item.get_equipement_type()
            # test si l'emplacement est vide
            if self.dic_equiped_item[item_equpmt_type] is None :

                if item.is_weapon_two_handed : 
                    if self.dic_equiped_item["secondary_weapon"] is None :
                        # Ajoute l'item au dico dic_equiped_item
                        self.dic_equiped_item["secondary_weapon"] = "locked"
                    else:
                        return None

                self.item_list.pop(item_index)
                self.dic_equiped_item[item_equpmt_type] = item
                item.is_equiped = True
                self.update()
                return item
            
        else:
            print("error: pas equipable")
            
    def unequipe_item(self, item_type):
        """Change les stats du joueur en fonction de l'item equipee"""
        if self.dic_equiped_item[item_type] is not None :
            item = self.dic_equiped_item[item_type]
            if item.is_weapon_two_handed : 
                self.dic_equiped_item["secondary_weapon"] = None
            self.dic_equiped_item[item_type] = None
            item.is_equiped = False
            self.add_item(item)
            self.update()
            return item

    # === CONSUMABLES ===

    def use_item(self, item_index):
        item = self.item_list[item_index]
        if type(item) is ConsumableItem :
            effects_list = item.use()
            if item.quantity <= 0 :
                self.update()
            return effects_list


    # === OTHER ===
    def listener(self):
        if self.is_changed :
            self.is_changed = False
            return True
        return False

    def draw(self, screen:pg.Surface, screen_size:tuple):
        pass

    def update(self):
        self.is_changed = True
        for i,item in enumerate(self.item_list) :
            item:Item
            if item.quantity <= 0:
                self.item_list.pop(i)

    
    def __repr__(self):
        return "Inventory Object"
    
    def __str__(self):
        str_to_return = "[ "
        for item in self.item_list:
            str_to_return += str(item) + ", "
        return str_to_return + " ]"




class DropedItem(pg.sprite.Sprite, Entity):

    def __init__(self, item:Item, cell_pos:tuple):

        super().__init__()
        self.item = item

        self.image = self.item.image
        self.base_image = self.image
        self.zoom_img()
        self.cell_pos = cell_pos
        self.rect = self.image.get_rect(topleft = (self.cell_pos[0]*32*Entity.zoom,
                                                   self.cell_pos[1]*32*Entity.zoom))
        
        self.is_hidden = False # Indique si l'item est caché


    def draw(self, screen:pg.Surface):
        screen.blit(self.image, self.rect)

    def update(self, player, camera_gap, mob_cell_pos):
        if player.previous_cell_pos == self.cell_pos :
            self.item = player.add_item(self.item)
            if self.item is None :
                self.kill()
        
        self.is_hidden = False
        if self.cell_pos in mob_cell_pos :
            self.is_hidden = True

        # Update la position (px) du joueur
        self.rect.topleft = (
                        (self.cell_pos[0]*32 + camera_gap[0])*Entity.zoom,
                        (self.cell_pos[1]*32 + camera_gap[1])*Entity.zoom
                        )