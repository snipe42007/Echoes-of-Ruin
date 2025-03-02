# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg
import random as rd



class StatusEffect():

    def __init__(self, name:str, duration:int, **kwargs):
        self.name = name
        self.duration = duration
        self.stats = kwargs

    def get_name(self):
        return self.name
    
    def get_duration(self):
        return self.duration
    
    def get_stat(self, stat_name:str):
        return self.stats[stat_name]

    def get_all_stats(self):
        return self.stats
    
    def change_duration(self, value:int):
        self.duration += value
    
    def update(self):
        if self.duration > 0 :
            self.duration -=1 
            return self.stats
        else:
            return None
        
    def __eq__(self, other):
        return self.name == other.name and self.stats == other.stats
    


class StatusEffectsHandler():

    def __init__(self):
        self.status_effects = []

    def add_status_effect(self, status_effect:StatusEffect):
        is_status_effect_exist = False
        for effect in self.status_effects :
            effect:StatusEffect
            if effect == status_effect :
                effect.change_duration(status_effect.get_duration())
                is_status_effect_exist = True
                break
        if not is_status_effect_exist :
            self.status_effects.append(status_effect)

    def remove_status_effect(self, status_effect:StatusEffect):
        i = 0
        for effect in self.status_effects :
            effect:StatusEffect
            if status_effect.get_name() == effect.get_name() :
                self.status_effects.pop(i)
            i+=1
    
    def clear(self):
        self.status_effects.clear()

    def update(self):
        status_effect_list = []
        for effect in self.status_effects :
            var = effect.update()
            if var is not None :
                status_effect_list.append(var)
            else :
                self.status_effects.remove(effect)
        return status_effect_list




if __name__ == '__main__':
    test = StatusEffectsHandler()
    test.add_status_effect(StatusEffect("Poison", 5, health=-10))
    test.add_status_effect(StatusEffect("Heal", 5, health=-5))
    for i in range(10):
        for stats_dic in test.update():
                print(stats_dic)
        if i == 2:
            test.remove_status_effect(StatusEffect("Poison", 3, health=-0))
    var = 0
    print(0 is var)