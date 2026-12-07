import pygame

def draw(screen):

    screen.fill((255, 255, 255))
    pygame.draw.rect(screen, (255, 0, 0), (200, 100, 150, 150), width = 1)
