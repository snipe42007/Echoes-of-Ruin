# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg
import random as rd


class Inventory(pg.sprite.Sprite):
    """Inventaire fait d'une liste."""

    def __init__(self, inventory_size):
        super().__init__()
        self.inventory = []
        self.inventory_size = inventory_size

    def add_item(self, item):
        """Ajoute l'item a l'inventaire s'il y a de la place.
        
        La fonction priorise le stackage et ajoute le reste dans une nouvelle case."""
        if len(self.inventory) <= self.inventory_size :
            if item.get_is_stackable():
                if self.search(item.get_name()):
                    # Ajoute l'item au stock deja present
                    rest = self.get_item_with_name(item.get_name()).add_quantity(item.get_quantity())
                    if rest > 0 :
                        if len(self.inventory) < self.inventory_size :
                            item.set_quantity(rest)
                            self.inventory.append(item)
                else:
                    self.inventory.append(item)
            else:
                self.inventory.append(item)

    def search(self, item_name:str) -> bool :
        """Recherche si un item avec ce nom est dans l'inventaire."""
        for i in range(len(self.inventory)):
            if self.inventory[i].get_name() == item_name :
                return True
        return False

    def get_item_with_name(self, item_name:str) -> any:
        """Retourn le premier item avec le nom passe en argument"""
        assert self.search(item_name), "L'item n'est pas present"
        for i in range(len(self.inventory)):
            if self.inventory[i].get_name() == item_name :
                return self.inventory[i]
    
    def get_item_with_index(self, index) -> any:
        """Retourn l'item avec l'indice passe en argument"""
        return self.inventory[index]
    
    def pop_item(self, index:int=-1) -> any:
        """Retourne et supprime l'item a l'indice donne."""
        return self.inventory.pop(index)
    
    def remove_item(self, item_name) -> None:
        """Supprime le premier item avec le nom donne."""
        item = self.get_item_with_name(item_name)
        self.inventory.remove(item)

    def change_index(self, previous_index, new_index):
        """Change la position d'un item dans l'inventaire."""
        self.inventory.insert(new_index, self.inventory[previous_index])
        self.inventory.pop(previous_index + 1)
    
    def __repr__(self):
        return "Inventory Object"
    
    def __str__(self):
        return str(self.inventory)




class Item(pg.sprite.Sprite):

    def __init__(
            self, name:str, quantity:int, 
            max_quantity:int, is_stackable:bool,
            **kwargs
            ):
        super().__init__()
        self.name = name
        self.quantity = quantity
        self.max_quantity = max_quantity
        self.is_stackable = is_stackable
        self.stats = kwargs

    def get_name(self):
        return self.name
    
    def get_is_stackable(self):
        return self.is_stackable
    
    def get_max_quantity(self):
        return self.max_quantity
    
    def get_quantity(self):
        return self.quantity
    
    def get_stat(self, stat_name:str):
        return self.stats[stat_name]
    
    def get_all_stats(self):
        return self.stats

    def set_quantity(self, value):
        self.quantity = value

    def add_quantity(self, value:int) -> int:
        if self.max_quantity >= self.quantity + value :
            self.quantity += value
            return 0 
        else:
            rest = self.quantity + value - self.max_quantity
            self.quantity = self.max_quantity
            return rest

    def update(self, *args, **kwargs):
        pass

    def __repr__(self):
        return self.name
    
    def __str__(self):
        return str((self.name,self.quantity, self.max_quantity, self.stats))


class UnstackableItem():
    
    def __init__(self, name:str, **kwargs):
        super().__init__()
        self.name = name
        self.stats = kwargs
        
    def get_name(self):
        return self.name
    
    def get_is_stackable(self):
        return False
    
    def get_max_quantity(self):
        return 1
    
    def get_quantity(self):
        return 1
    
    def get_stat(self, stat_name:str):
        return self.stats[stat_name]
    
    def get_all_stats(self):
        return self.stats

    def update(self, *args, **kwargs):
        pass

    def __repr__(self):
        return self.name
    
    def __str__(self):
        return str((self.name, self.stats))


class ConsumableItem(Item):
    
    def __init__(self, name, quantity, max_quantity, is_stackable, **kwargs):
        super().__init__(
            name = name, quantity=quantity, 
            max_quantity=max_quantity, is_stackable=is_stackable,
            )
        self.stats = kwargs
        
    def use(self):
        print(self.stats)


class EquipableItem(UnstackableItem):
    
    def __init__(self, name:str, equipement_type:str, **kwargs):
        # equipement_type est le type de l'item ( chestplate, helmet, main_weapon...)
        # Utile pour savoir ou l'equiper
        super().__init__(name = name)
        self.equipement_type = equipement_type
        self.stats = kwargs
    
    def get_equipement_type(self):
        return self.equipement_type
        
    

if __name__ == '__main__':
    item1 = UnstackableItem("sword", damage=10)
    item2 = Item("gold",10, 100, True)
    item3 = Item("gold",90, 100, True)
    item4 = ConsumableItem("Bread", 2, 5, True, weight=2)
    inv = Inventory(5)
    item4.use()
    
    inv.add_item(Item("sword", 1, 2, False, damage=10))
    inv.add_item(Item("sword", 1, 2, False, damage=10))
    inv.add_item(Item("gold",10, 100, True))
    inv.add_item(Item("gold",90, 100, True))
    inv.add_item(Item("stone",90, 100, True))
    print(inv)
    inv.change_index(3,1)
    print(inv)
    inv.add_item(Item("stone",50, 100, True))
    print(inv)
    print(inv.get_item_with_index(-1).get_quantity())
    inv.add_item(ConsumableItem("Bread", 2, 5, True, weight=2))
    print(inv)
    print(item4.add_quantity(5))