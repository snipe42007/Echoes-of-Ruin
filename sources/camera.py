# ======================
# === INITIALISATION ===
# ======================

# === IMPORTATIONS ===
# Iportation de toutes les bibliotheques
import pygame as pg


class Camera():
    def __init__(self, center_of_camera:tuple, borderless_camera:bool=True):
        self.center_of_camera = center_of_camera
        self.is_camera_borderless = borderless_camera
        self.is_camera_free = False
        self.camera_gap = (0, 0)

    def toggle_free_camera(self):
        """Permet de se balader en camera libre"""
        self.is_camera_free = True


    def update(
            self, screen:pg.Surface, key_pressed, deltatime,
            center_of_camera:tuple=(0, 0), target_movement:tuple=(0, 0)
            ):
        
        
        if self.is_camera_free :
            # --- CAMERA LIBRE (DEV) ---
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
            return self.camera_gap, camera_movement
        else:
            self.center_of_camera = center_of_camera
            WIDTH, HEIGHT = screen.get_width(), screen.get_height()
            self.camera_gap = (
                self.center_of_camera[0] + WIDTH,
                self.center_of_camera[1] + HEIGHT
            )
            return self.camera_gap, camera_movement