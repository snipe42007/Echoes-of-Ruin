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
        self.murs={'N':False, 'E':False, 'S':False, 'O':False}
    
    def update(self):
        self.screen.blit(self.image, self.rect)
        pygame.draw.rect(self.screen, 'white', self.rect, 1)
