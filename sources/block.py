import pygame

# ========================
#      CLASSE GROUND
# ========================

class Block(pygame.sprite.Sprite):
    
    # --- Init fonction ---
    def __init__(self, screen, x, y, width, height, image):
        super().__init__()
        self.screen = screen
        self.image = image
        self.rect = pygame.Rect(x, y, width, height)
    
    def update(self,movement):
        self.rect.x += round(movement[0])
        self.rect.y += round(movement[1])
