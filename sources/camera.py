# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg


class Camera():
    def __init__(self, center_of_camera:tuple):
        self.center_of_camera = center_of_camera
        self.is_camera_free = True
        self.camera_gap = (0, 0)


    def toggle_free_camera(self):
        """Permet de se balader en camera libre"""
        self.is_camera_free = True


    def toggle_camera_on_player(self):
        """Centre la camera sur le joueur"""
        self.is_camera_free = False


    def get_is_camera_free(self):
        """Indique si la camera est libre"""
        return self.is_camera_free


    def update(
            self, screen:pg.Surface, key_pressed, deltatime,
            center_of_camera:tuple=(0, 0)
            ):
        """Retourne le tuple camera_gap utilisé dans le positionement des elmts"""
        
        if self.is_camera_free :
            # Permet de se deplacer en camera libre sur la map 
            # Ce n est qu une illusion car on decale en realite tous les elmt vers la direction inverse
            camera_movement = [0,0]
            camera_speed = 300 * deltatime  # Vitesse de la camera en pixel/sec (300px/sec)
            if key_pressed[pg.K_z] : # Ce qui entre crochet est la touche demandee, le tout est un booleen
                camera_movement[1] += camera_speed
            if key_pressed[pg.K_s] :
                camera_movement[1] -= camera_speed
            if key_pressed[pg.K_q]:
                camera_movement[0] += camera_speed
            if key_pressed[pg.K_d] :
                camera_movement[0] -= camera_speed
            self.camera_gap = (round(self.camera_gap[0] + camera_movement[0]), 
                        round(self.camera_gap[1] + camera_movement[1]))
            return self.camera_gap
        
        else:
            # Camera centree sur le joueur
            self.center_of_camera = center_of_camera
            WIDTH, HEIGHT = screen.get_width(), screen.get_height()
            self.camera_gap = (
                self.camera_gap[0] - self.center_of_camera[0] + WIDTH//2,
                self.camera_gap[1] -self.center_of_camera[1] + HEIGHT//2
            )
            return self.camera_gap