# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg

from text_handler import Text
from button import ClickableObject, Button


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

    zoom = 3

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
                is_stackable:bool, effects:list=[], **kwargs
                ):
        super().__init__(
                        name, image, quantity, 
                        max_quantity, is_stackable, kwargs
                        )
        self.effects = effects
        
    def use(self):
        """Utilise l'item et retourne les effets qu'il produit"""
        self.quantity -= 1
        return self.effects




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
                        return

                self.item_list.pop(item_index)
                self.dic_equiped_item[item_equpmt_type] = item
                item.is_equiped = True
                self.update()
            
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

    # === CONSUMABLES ===

    def use_item(self, item_index):
        item = self.item_list[item_index]
        if type(item) is ConsumableItem :
            item.use()
            if item.quantity <= 0 :
                self.update()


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



class ItemStatViewer():

    

    def __init__(self, x, y, item:Item=None):

        self.text_list = []

        self.zoom = 3
        self.bg_img = pg.Surface((150*self.zoom, 100*self.zoom))
        self.bg_img.fill((100,100,100))
        self.bg_rect = self.bg_img.get_rect(topleft=(x,y))
        
        self.item = item

    def change_item(self, item):
        self.item = item
        self.create_text_list()

    def create_text_list(self):
        if self.item is not None :
            self.item:Item
            self.text_list.clear()
            self.text_list.append(
                Text("arial","Nom : " + self.item.name,
                     (0,0,0), (30,30), (20,40),
                     is_text_centered=False)
                )
            
            if self.item.is_stackable :
                self.text_list.append(
                    Text("arial", "Quantité : " + str(self.item.quantity),
                        (0,0,0), (30,30),
                        (20, 40*len(self.text_list)+40),
                        is_text_centered=False)
                    )
                
            self.text_list.append(
                Text("arial","Effets : " + str(self.item.stats),
                     (0,0,0), (30,30), 
                     (20,40*len(self.text_list)+40),
                     is_text_centered=False)
                )

    def draw(self, screen:pg.Surface):
        self.bg_img.fill((100,100,100))

        self.create_text_list()
        
        for text in self.text_list :
            text:Text
            text.draw(self.bg_img)
        screen.blit(self.bg_img, self.bg_rect)
        pg.draw.rect(screen, (0,0,0),self.bg_rect, 2)

    def update(self):
        return self.item





class ItemSlot(ClickableObject):

    zoom = 3

    def __init__(self, image, x, y, item_index:int=None, item:Item=None):


        self.slot_img = pg.transform.scale_by(image, ItemSlot.zoom)
        self.slot_rect = self.slot_img.get_rect(topleft=(x, y))

        self.item = item
        self.item_index =item_index
        if self.item is not None :
            self.slot_img.blit(
                pg.transform.scale_by(self.item.image, ItemSlot.zoom),
                (2*ItemSlot.zoom, 2*ItemSlot.zoom)
                )
            
        self.is_hover = False
        self.is_pressed_with_m1 = False
        self.is_pressed_with_m3 = False

        super().__init__(self.slot_rect)
    
    def draw(self, screen:pg.Surface):

        screen.blit(self.slot_img, self.slot_rect)

        if self.is_pressed_with_m1 :
            pg.draw.rect(screen, (180,180,0), self.slot_rect, 1)
        elif self.is_hover :
            pg.draw.rect(screen, (200,200,200), self.slot_rect, 1)
        else:
            pg.draw.rect(screen, (20,20,20),self.slot_rect, 1)


    def update(self) -> tuple[bool, bool, bool]:

        #self.slot_rect.topleft = (self.slot_rect.x+scroll_gap[0], self.slot_rect.y+scroll_gap[1])
        self.is_hover, self.is_pressed_with_m1,self.is_pressed_with_m3 = self.check_if_clicked()
        return self.is_hover, self.is_pressed_with_m1,self.is_pressed_with_m3




class ItemSlotHolder():

    def __init__(self, x , y, inventory:Inventory, screen_size:tuple, number_column:int=10):
        
        self.inventory = inventory
        self.WIDTH, self.HEIGHT = screen_size
        self.nb_col = number_column

        self.is_changed = False
        self.zoom = 3
        self.margin = 40    # Margin du Viewer

        # Item Slot
        self.item_slot_img = pg.image.load("../assets/images/items/item_slots/item_slot.png")
        self.item_slot_list = []
        

        # Background Image et Rect
        self.bg_img = pg.Surface(
            (32*self.zoom*(self.nb_col+1),
            (self.HEIGHT - (self.margin + y)*2 )//(32*self.zoom)*(32*self.zoom))
        )
        self.bg_img.fill((100,100,100))
        self.bg_rect = self.bg_img.get_rect(topleft=(x, y))


    def create_item_slots(self):
        self.is_changed = True
        self.item_slot_list.clear()

        for i in range(self.inventory.item_list_size):
            item = None
            if i < len(self.inventory.item_list) :
                item = self.inventory.item_list[i]
            # Creation du slot
            self.item_slot_list.append(
                ItemSlot(
                    self.item_slot_img, 
                    i%self.nb_col*(32*self.zoom)+self.margin+self.bg_rect.x, 
                    i//self.nb_col*(32*self.zoom)+self.margin+self.bg_rect.y,
                    i, item
                    )
                )

    def listener(self):
        """Permet d'indiquer s'il y a du changement au coeur de l'objet"""
        if self.is_changed :
            self.is_changed = False
            return True
        return False
    

    def draw(self, screen:pg.Surface):
        screen.blit(self.bg_img,self.bg_rect)
        for item_slot in self.item_slot_list :
            item_slot:ItemSlot
            item_slot.draw(screen)


    def update(self):
        if self.inventory.listener():
            self.create_item_slots()
        
        tuple_to_return = None
        for item_slot in self.item_slot_list :
            item_slot:ItemSlot

            var = item_slot.update()
            if var[1] or var[2]:
                tuple_to_return = (
                    item_slot,
                    var[1],var[2]
                    )
        return tuple_to_return




class EquipementSlotHolder():

    def __init__(self, x , y, inventory:Inventory, screen_size:tuple):

        self.inventory = inventory
        self.equiped_items_dic = inventory.dic_equiped_item
        self.WIDTH, self.HEIGHT = screen_size

        self.is_changed = False
        self.zoom = 3
        self.margin = 40    # Margin du Viewer

        # Item Slot
        path = "../assets/images/items/item_slots/"
        self.empty_slot_img = pg.image.load(path+"item_slot.png")
        self.locked_slot_img = pg.image.load(path+"locked_item_slot.png")

        self.item_slot_img = {
            key:pg.image.load(path+key+"_slot.png") for key in self.equiped_items_dic.keys()
            }
        self.item_slot_coord = {
            "helmet":(0, 1),
            "chestplate":(1, 1),
            "pants":(2, 1),
            "boots":(3,1),
            "necklace":(0,2),
            "ring":(2, 2),
            "main_weapon":(1,0),
            "secondary_weapon":(1, 2),
            "accessory":(2, 0)
            }
        self.item_slot_list = []
        

        # Background Image et Bg Rect
        self.bg_img = pg.Surface(
            (32*self.zoom*(4),
            (self.HEIGHT - (self.margin + y)*2 )//(32*self.zoom)*(32*self.zoom))
        )
        self.bg_img.fill((100,100,100))
        self.bg_rect = self.bg_img.get_rect(topleft=(x, y))

    def create_item_slots(self):
        self.is_changed = True
        self.item_slot_list.clear()
        for key, item in self.equiped_items_dic.items():
            img =self.item_slot_img[key]

            # Img
            if item is not None:
                if item == "locked":
                    img = self.locked_slot_img
                    item = None
                else:
                    img = self.empty_slot_img

            self.item_slot_list.append(
                ItemSlot(
                    img,
                    self.bg_rect.x+self.margin+(32*self.zoom)*self.item_slot_coord[key][1],
                    self.bg_rect.y+self.margin+(32*self.zoom)*self.item_slot_coord[key][0],
                    item=item
                    )
                )

    def listener(self):
        if self.is_changed :
            self.is_changed = False
            return True
        return False
    
    def draw(self, screen:pg.Surface):
        screen.blit(self.bg_img,self.bg_rect)
        for item_slot in self.item_slot_list :
            item_slot:ItemSlot
            item_slot.draw(screen)

    def update(self):
        if self.inventory.listener():
            self.create_item_slots()
        
        tuple_to_return = None
        for item_slot in self.item_slot_list :
            item_slot:ItemSlot

            var = item_slot.update()
            if var[1] or var[2] :
                tuple_to_return = (
                    item_slot,
                    var[1],var[2]
                    )
        return tuple_to_return





# Contient le ItemSlotHolder, le ItemStatViewer et le Equipement
class InventoryViewer():

    
    
    def __init__(self, inventory:Inventory, screen_size:tuple, number_column:int=5):

        self.inventory = inventory
        self.selected_item_slot = None
        self.WIDTH, self.HEIGHT = screen_size
        self.nb_col = number_column
        
        self.padding = 40
        
        self.item_slot_holder = ItemSlotHolder(
            (self.WIDTH//3 + self.padding), self.padding, 
            self.inventory, screen_size, self.nb_col
            )
        self.item_stat_viewer = ItemStatViewer(
            self.WIDTH//3*2 + self.padding,
            self.padding
            )
        self.equipement_slot_holder = EquipementSlotHolder(
            self.padding, self.padding,
            self.inventory, screen_size
        )
        
        # === Buttons ===
        self.active_button_list = []

        self.use_button = Button(
            self.WIDTH//3*2 + self.padding,
            self.HEIGHT//2 + self.padding,
            (500,100),
            "arial",
            "Use", (36,36,36), (40,40),(10,30),
            (89,89,89)
            )
        self.equipe_button = Button(
            self.WIDTH//3*2 + self.padding,
            self.HEIGHT//2 + self.padding+100,
            (500,100),
            "arial",
            "Equipe", (36,36,36), (40,40),(10,30),
            (89,89,89)
            )
        self.unequipe_button = Button(
            self.WIDTH//3*2 + self.padding,
            self.HEIGHT//2 + self.padding+200,
            (500,100),
            "arial",
            "Unequipe", (36,36,36), (40,40),(10,30),
            (89,89,89)
            )
        self.destroy_button = Button(
            self.WIDTH//3*2 + self.padding,
            self.HEIGHT//2 + self.padding+300,
            (500,100),
            "arial",
            "Destroy", (36,36,36), (40,40),(10,30),
            (89,89,89)
            )
        
        self.use_button.is_active = False
        self.equipe_button.is_active = False
        self.unequipe_button.is_active = False
        self.destroy_button.is_active = False
        
        self.refresh()


    def refresh(self):

        self.use_button.is_active = False
        self.equipe_button.is_active = False
        self.unequipe_button.is_active = False
        self.destroy_button.is_active = False

        self.item_slot_holder.create_item_slots()
        self.equipement_slot_holder.create_item_slots()

        self.item_stat_viewer.change_item(None)

        self.item_slot_holder.listener()
        self.equipement_slot_holder.listener()


    def activate_buttons(self, item):
        
        self.active_button_list.clear()

        self.use_button.is_active = False
        self.equipe_button.is_active = False
        self.unequipe_button.is_active = False
        self.destroy_button.is_active = False

        if type(item) is ConsumableItem :
            self.use_button.is_active = True
            self.destroy_button.is_active = True

            self.active_button_list.append(self.use_button)
            self.active_button_list.append(self.destroy_button)

        elif type(item) is EquipableItem :
            if not item.is_equiped :
                self.equipe_button.is_active = True
                self.destroy_button.is_active = True

                self.active_button_list.append(self.equipe_button)
                self.active_button_list.append(self.destroy_button)

            else :
                self.unequipe_button.is_active = True
                self.active_button_list.append(self.unequipe_button)

    def draw(self, screen):

        self.item_slot_holder.draw(screen)
        self.item_stat_viewer.draw(screen)
        self.equipement_slot_holder.draw(screen)

        for active_button in self.active_button_list :
            active_button.draw(screen)


    def update(self):
        
        # tuple( item, item_slot, is_hover, m1, m3 )
        result = self.equipement_slot_holder.update()
        # Changement de l'affichage des stats si clic gauche
        if result is not None :
            item_slot, is_m1, is_m3 = result
            if is_m1:
                self.selected_item_slot = item_slot
                self.item_stat_viewer.change_item(item_slot.item)
                self.activate_buttons(item_slot.item)
        else:
            result = self.item_slot_holder.update()
            # Changement de l'affichage des stats si clic gauche
            if result is not None :
                item_slot, is_m1, is_m3 = result
                if is_m1:
                    self.selected_item_slot = item_slot
                    self.item_stat_viewer.change_item(item_slot.item)
                    self.activate_buttons(item_slot.item)

        # S'il y a du changement, on refresh
        if self.item_slot_holder.listener() or self.equipement_slot_holder.listener():
            self.refresh()

        for i, active_button in enumerate(self.active_button_list) :
            active_button.rect.y = self.HEIGHT//2 + self.padding + i* 110

        
        
        if self.use_button.update():
            self.inventory.use_item(self.selected_item_slot.item_index)
            ClickableObject.is_m1_pressed = False

        if self.equipe_button.update():
            self.inventory.equipe_item(self.selected_item_slot.item_index)

        if self.unequipe_button.update():
            self.inventory.unequipe_item(self.selected_item_slot.item.equipement_type)

        if self.destroy_button.update():
            self.inventory.remove_item(self.selected_item_slot.item.name,
                                        self.selected_item_slot.item.quantity)




if __name__ == '__main__':

    


    path = "../assets/images/items/weapons/"
    DEFAULT = pg.image.load(path+"Dagger.png")
    SWORD = pg.image.load(path+"Sword.png")
    CLUB = pg.image.load(path+"Wooden_club.png")
    SPIKED_CLUB = pg.image.load(path+"Spiked_wooden_club.png")
    BIG_SWORD = pg.image.load(path+"Greatsword.png")
    BF_SWORD =pg.image.load(path+"Heavy_greatsword.png")
    SCIMITAR = pg.image.load(path+"Scimitar.png")
    SPEAR =pg.image.load(path+"Goblin_spear.png")
    D_DAGGER =pg.image.load(path+"Double_dagger.png")

    inv = Inventory(20)
    inv.add_item(EquipableItem("Heavy Sword",BIG_SWORD, "main_weapon",False, damage=50))
    inv.add_item(EquipableItem("Sword", SWORD, "main_weapon",False, damage=20))
    inv.add_item(EquipableItem("Dagger", DEFAULT, "secondary_weapon",False, damage=10, attack_speed=10))
    inv.add_item(EquipableItem("Two-Handed Sword",BF_SWORD, "main_weapon",True, damage=90))
    inv.add_item(EquipableItem("Cimeterre", SCIMITAR, "main_weapon",False, damage=30))
    inv.add_item(EquipableItem("Double Dagger", D_DAGGER, "main_weapon",True, damage=20, attack_speed=5))
    inv.add_item(EquipableItem("Gourdin",CLUB, "main_weapon",False, damage=30))
    inv.add_item(EquipableItem("Gourdin à pointes", SPIKED_CLUB, "main_weapon",False, damage=35))
    inv.add_item(EquipableItem("Lance de Goblin", SPEAR, "main_weapon",True, damage=30,attack_range=1))
    inv.add_item(ConsumableItem("Gold", DEFAULT,0, 100, True))
    inv.add_item(ConsumableItem("Gold", DEFAULT,90, 100, True))
    inv.add_item(ConsumableItem("Diamond", DEFAULT, 10, 100, True))

    inv.equipe_item(0)

    print(inv)
    inv.add_item(ConsumableItem("Gold",DEFAULT,90, 100, True))

    print(inv.dic_equiped_item)

    pg.init()

    info_object = pg.display.Info()
    # Constantes
    WIDTH,HEIGHT = info_object.current_w, info_object.current_h  # Taille de la fenetre
    WIN = pg.display.set_mode((WIDTH,HEIGHT), pg.RESIZABLE)
    run = True
    inv_visible = False
    is_m1_pressed = False
    is_m3_pressed = False

    clock = pg.time.Clock()  # Permet de limiter le framerate


    inv_view = InventoryViewer( inv, (WIDTH,HEIGHT))
    inv_view.item_slot_holder.create_item_slots()


    while run :   # <-- Tant que run est vrai, le jeu continue de tourner
        
        deltatime = clock.tick(15) * 0.001  # Garantit un deplacement en pixel/sec constant

        # ==============
        # === INPUTS ===
        # ==============
        key_pressed = pg.key.get_pressed()   # Recupere les touches pressees
        mouse_pos_x, mouse_pos_y = pg.mouse.get_pos()       # Recupere la position de la sourie
        # Recupere la position absolue de la souris (sera utile quand on aura des boutons a clic)
        abs_mouse_px_pos = (mouse_pos_x, mouse_pos_y)

        ClickableObject.mouse_px_pos = abs_mouse_px_pos
        

        # ==============
        # === EVENTS ===
        # ==============
        
        # === MAIN EVENT ===
        # Event qui doivent etre constement actifs
        for event in pg.event.get(): # Recupere tous les event chaque frame
            if event.type == pg.QUIT or (
                event.type == pg.KEYDOWN and event.key == pg.K_a
                ): # Permet de fermet la fenetre
                run = False
            if event.type == pg.KEYDOWN:
                # MODE PLEIN ECRAN
                if event.key == pg.K_e:
                    inv.unequipe_item("main_weapon")
                    #inv.add_item(ConsumableItem("Gold",90, 100, True))
                if event.key == pg.K_r:
                    inv.equipe_item(-1)

            if event.type == pg.MOUSEBUTTONDOWN :
                if event.button == 1 : # Clic Gauche
                    ClickableObject.is_m1_pressed = True
                if event.button == 3 : # Clic Gauche
                    ClickableObject.is_m3_pressed = True

            if event.type == pg.MOUSEBUTTONUP :
                if event.button == 1 : # Clic Gauche      
                    ClickableObject.is_m1_pressed = False
                if event.button == 3 : # Clic Gauche
                    ClickableObject.is_m3_pressed = False
        
        WIN.fill("darkgrey")
        inv_view.update()
        inv_view.draw(WIN)
        

        pg.display.update()