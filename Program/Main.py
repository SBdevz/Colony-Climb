import pygame
from sys import exit

gameWidth = 960
gameHeight = 540

pygame.init()
window = pygame.display.set_mode((gameWidth, gameHeight))
pygame.display.set_caption("Colony Climb")
clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    pygame.display.update()
    clock.tick(60)
