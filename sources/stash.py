# Echoes of Ruin
# Rhein, Corbeil, Magnaudeix, Godin
# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg

from player import Player
from entity import Entity
from button import ClickableObject
from event_listener import create_button
from item import ConsumableItem, EquipableItem
from inventory_loop import ItemSlotHolder, ItemStatViewer, EquipementSlotHolder


class Stash:

    zoom = 2

    def __init__(self, stash_inv, player_inv, screen_size):

        self.WIDTH, self.HEIGHT = screen_size

        self.stash_inv = stash_inv
        self.player_inv = player_inv
        
        self.item_in_stash = False

        self.button_list = []
        self.active_button_list = []

        self.selected_item_slot = None

        self.create_view(screen_size, self.player_inv)

    def create_view(self, screen_size, player_inv):
        self.WIDTH, self.HEIGHT = screen_size
        self.player_inv = player_inv
        self.padding = 40
        print(self.stash_inv)

        self.stash_item_slot_holder = ItemSlotHolder(
            self.padding,
            self.padding,
            self.WIDTH // 3 - self.padding * 2,
            self.HEIGHT - self.padding * 2,
            self.stash_inv,
            screen_size,
        )

        self.player_item_slot_holder = ItemSlotHolder(
            self.WIDTH // 3 * 2 + self.padding,
            self.padding,
            self.WIDTH // 3 - self.padding * 2,
            self.HEIGHT - self.padding * 2,
            self.player_inv,
            screen_size,
        )

        self.stat_viewer = ItemStatViewer(
            self.WIDTH // 3 + self.padding,
            self.HEIGHT // 2 - self.padding * 2,
            self.WIDTH // 3 - self.padding * 2,
            self.HEIGHT // 2 - self.padding * 2,
        )

        self.equipement_holder = EquipementSlotHolder(
            self.WIDTH // 3 + self.padding,
            self.padding,
            self.WIDTH // 3 - self.padding * 2,
            self.HEIGHT // 2 - self.padding * 2,
            self.player_inv,
            screen_size,
        )

        (
            self.equip_button,
            self.unequip_button,
            self.deposit_button,
            self.destroy_button
        ) = create_button(
            (500, 100), "Equiper", "Désequiper", "Déposer", "Détruire"
        )
        self.refresh()
    

    def activate_buttons(self, item):
        self.active_button_list.clear()

        self.deposit_button.is_active = False
        self.equip_button.is_active = False
        self.unequip_button.is_active = False
        self.destroy_button.is_active = False

        if type(item) is ConsumableItem:
            self.deposit_button.is_active = True
            self.active_button_list.append(self.deposit_button)
            
            self.destroy_button.is_active = True
            self.active_button_list.append(self.destroy_button)

        elif type(item) is EquipableItem:
            if not item.is_equiped:
                self.deposit_button.is_active = True
                self.active_button_list.append(self.deposit_button)
                if not self.item_in_stash :
                    self.equip_button.is_active = True
                    self.active_button_list.append(self.equip_button)
                    
                self.destroy_button.is_active = True
                self.active_button_list.append(self.destroy_button)

            else:
                self.unequip_button.is_active = True
                self.active_button_list.append(self.unequip_button)

        for i, active_button in enumerate(self.active_button_list):
            active_button.rect.x = self.WIDTH // 3 * 2 + self.padding * 2
            active_button.rect.y = self.HEIGHT // 2 + self.padding + i * 50 * Stash.zoom

    def refresh(self):
        if self.selected_item_slot is not None:
            print(self.selected_item_slot, self.selected_item_slot.item)
        self.equipement_holder.create_item_slots()
        self.player_item_slot_holder.create_item_slots()
        self.stat_viewer.create_text_list()
        self.stash_item_slot_holder.create_item_slots()
        
        self.player_item_slot_holder.listener()
        self.stash_item_slot_holder.listener()
        self.equipement_holder.listener()
        
        for active_button in self.active_button_list:
            active_button.is_active = False

    def draw(self, screen):
        self.stash_item_slot_holder.draw(screen)
        self.stat_viewer.draw(screen)
        self.equipement_holder.draw(screen)
        self.player_item_slot_holder.draw(screen)

        for active_button in self.active_button_list:
            active_button.draw(screen)

    def update(self, player: Player):

        # tuple( item_slot, m1, m3 )
        result = self.stash_item_slot_holder.update()
        if result is not None:
            item_slot, m1, m3 = result
            print(item_slot, item_slot.item)
            if m1:
                self.selected_item_slot = item_slot
                self.item_in_stash = True
                self.stat_viewer.change_item(item_slot.item)
                self.activate_buttons(item_slot.item)
        else:
            result = self.player_item_slot_holder.update()
            if result is not None:
                item_slot, m1, m3 = result
                if m1:
                    self.selected_item_slot = item_slot
                    self.item_in_stash = False
                    self.stat_viewer.change_item(item_slot.item)
                    self.activate_buttons(item_slot.item)
            else:
                result = self.equipement_holder.update()
                if result is not None:
                    item_slot, m1, m3 = result
                    if m1:
                        self.selected_item_slot = item_slot
                        self.stat_viewer.change_item(item_slot.item)
                        self.activate_buttons(item_slot.item)

        self.player_item_slot_holder.update()
        self.equipement_holder.update()
        self.stat_viewer.update()

        # S'il y a du changement, on refresh
        if (
            self.player_item_slot_holder.listener()
            or self.stash_item_slot_holder.listener()
            or self.equipement_holder.listener()
        ):
            self.refresh()

        if self.deposit_button.update():
            for item in self.player_inv.item_list :
                if item is self.selected_item_slot.item :
                    self.player_inv.transfer_item(self.stash_inv, self.selected_item_slot.item)
                    self.selected_item_slot = None
                    ClickableObject.is_m1_pressed = False
                    return
                
            for item in self.stash_inv.item_list :
                if item is self.selected_item_slot.item :
                    self.stash_inv.transfer_item(self.player_inv, self.selected_item_slot.item)
                    self.selected_item_slot = None
                    ClickableObject.is_m1_pressed = False
                    break

        if self.equip_button.update():
            player.equip_item(self.selected_item_slot.item_index)

        if self.unequip_button.update():
            player.unequip_item(self.selected_item_slot.item.equipement_type)

        if self.destroy_button.update():
            player.remove_item(
                self.selected_item_slot.item.name, self.selected_item_slot.item.quantity
            )


def stash_loop(screen, clock, stash, player, inv_viewer, is_refresh=False):
    run = True
    mode = "stash"

    ClickableObject.is_m1_pressed = False
    ClickableObject.is_m3_pressed = False

    # --- CLOCK ET DELTATIME ---
    clock.tick(Entity.FPS)

    abs_mouse_px_pos = pg.mouse.get_pos()

    for event in pg.event.get():  # Recupere tous les event chaque frame
        if event.type == pg.QUIT:
            run = False

        if event.type == pg.MOUSEBUTTONDOWN:
            if event.button == 1:  # Clic Gauche
                ClickableObject.is_m1_pressed = True
            if event.button == 3:  # Clic Droit
                ClickableObject.is_m3_pressed = True

        if event.type == pg.MOUSEBUTTONUP:
            if event.button == 1:  # Clic Gauche
                ClickableObject.is_m1_pressed = False
            if event.button == 3:  # Clic Droit
                ClickableObject.is_m3_pressed = False

        if event.type == pg.KEYDOWN:
            if event.key == pg.K_e:
                mode = "generate_level"
                inv_viewer.refresh()

    ClickableObject.mouse_px_pos = abs_mouse_px_pos

    screen.fill("darkgrey")

    if is_refresh :
        stash.refresh()
        is_refresh = False
    stash.update(player)
    stash.draw(screen)

    pg.display.update()
    return run, mode, is_refresh
