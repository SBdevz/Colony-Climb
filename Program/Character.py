import pygame

class Character(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("Art/Ant Sprite/AntStanding.png") 
        self.rect = self.image.get_rect()
        self.rect.center = (x,y)

