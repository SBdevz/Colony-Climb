import pygame
from sys import exit
import time

from Character import Character

gameWidth = 960
gameHeight = 540

pygame.init()
window = pygame.display.set_mode((gameWidth, gameHeight))
pygame.display.set_caption("Colony Climb")
clock = pygame.time.Clock()

character_group = pygame.sprite.Group()
character = Character(gameWidth // 2, gameHeight // 2)
character_group.add(character)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
    window.fill((50, 50, 50))
    character_group.draw(window)
    pygame.display.update()
    clock.tick(60)


