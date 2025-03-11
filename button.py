import pygame 

class Button():
    def __init__(self, x, y, image, scale, enabled=True):
        width = image.get_width()
        height = image.get_height()
        self.original_image = pygame.transform.scale(image, (int(width * scale), int(height * scale)))
        self.image = self.original_image.copy()
        self.rect = self.image.get_rect(topleft=(x, y))
        self.clicked = False
        self.enabled = enabled

    def draw(self, surface):
        action = False
        pos = pygame.mouse.get_pos()

        if self.enabled:
            # Effet de survol (légère réduction de luminosité)
            if self.rect.collidepoint(pos):
                self.image.set_alpha(100)  # Rendre un peu transparent
                if pygame.mouse.get_pressed()[0] == 1 and not self.clicked:
                    action = True
                    self.clicked = True
            else:
                self.image.set_alpha(255)  # Opacité normale

            if pygame.mouse.get_pressed()[0] == 0:
                self.clicked = False
        else:
            self.image.set_alpha(100)  # Rendre le bouton plus transparent si désactivé

        surface.blit(self.image, self.rect.topleft)
        return action

    def set_enabled(self, enabled):
        self.enabled = enabled
