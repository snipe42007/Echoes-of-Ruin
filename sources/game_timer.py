


class Timer():
    """Compte le temps comme un minuteur. default_time est en secondes"""
    def __init__(self, default_time:float, ascending:bool=False ):
        self.default_time = default_time    # Indique le temps par defaut ( temps a ateindre ou temps de depart)
        self.ascending = ascending    # Indique si le timer augmente ou diminue
        self.is_counting = False      # Indique si le timer est actif (s'il compte)
        # Initialise l'atribut time
        if self.ascending :
            self.time = 0
        else :
            self.time = self.default_time

    def init(self):
        """Demare le timer avec ses valeurs par defaut"""
        self.is_counting = True
        if self.ascending :
            self.time = 0
        else :
            self.time = self.default_time

    def reset(self):
        """Stop le timer et met ses valeurs par defaut"""
        self.is_counting = False
        if self.ascending :
            self.time = 0
        else :
            self.time = self.default_time

    def stop(self):
        """Met le timer en pause"""
        self.is_counting = False
    
    def resume(self):
        """Reprend le timer la ou il s'est arrete"""
        self.is_counting = True

    def get_time(self):
        """Renvoie le temps actuel"""
        return self.time

    def update(self, deltatime:float) -> bool:
        """Update le timer et renvoie True si le timer est finie.
        Renvoie False sinon"""
        if self.is_counting :
            if self.ascending : 
                if self.time < self.default_time :
                    self.time += deltatime
                    return False
                else:
                    self.time = 0
                    self.is_counting = False
                    return True
            else :
                if self.time > 0 :
                    self.time -= deltatime
                    return False
                else :
                    self.time = self.default_time
                    self.is_counting = False
                    return True
