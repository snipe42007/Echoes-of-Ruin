# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques

class StatusEffect():
    """Un effet de status dont les effets sont permanent (soin, poison, etc...)"""

    def __init__(self, name:str, duration:int, is_permanent:bool=False, **kwargs):
        self.name = name
        self.duration = duration
        self.is_permanent = is_permanent
        self.stats = kwargs
    
    def change_duration(self, value:int):
        self.duration += value

    def copy(self):
        var = StatusEffect(self.name, self.duration, self.is_permanent)
        var.stats = self.stats.copy()
        return var
    
    def update(self):
        if self.duration > 0 :
            self.duration -=1 
            return self.stats
        else:
            return None
        
    def __eq__(self, other):
        return self.name == other.name and self.stats == other.stats
    
    def __repr__(self):
        return str((self.name, self.duration, self.stats))


class StatusEffectsHandler():

    def __init__(self):
        self.status_effects = []

    def add_status_effect(self, status_effect:StatusEffect):
        is_status_effect_exist = False
        for effect in self.status_effects :
            if effect == status_effect :
                effect.change_duration(status_effect.duration)
                is_status_effect_exist = True
                break
        if not is_status_effect_exist :

            self.status_effects.append(status_effect.copy())

    def remove_status_effect(self, i):
        self.status_effects.pop(i)
    
    def clear(self):
        self.status_effects.clear()

    def update(self):
        print(self.status_effects)
        effect_stats_list = []
        for i in range(len(self.status_effects)-1, -1,-1) :
            effect = self.status_effects[i]
            var = effect.update()
            
            if var is not None :
                effect_stats_list.append(var)
            else :
                if effect.is_permanent :
                    pass
                    #effect_stats_list.append({ key: - value for key,value in effect.stats.items()})
                self.remove_status_effect(i)
        return effect_stats_list


if __name__ == "__main__" :
    heal = StatusEffect("Heal", 1, True, health=10)
    speed_boost = StatusEffect("Boost de vitesse", 1, False, movement_speed=20)

    stat_handler = StatusEffectsHandler()
    stat_handler.add_status_effect(heal)
    print(heal, stat_handler.status_effects)
    stat_handler.update()