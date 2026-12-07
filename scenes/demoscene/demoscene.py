
screen.fill((0, 0, 0))
fg = pygame.image.load(os.path.join(scene_dir, "triangles.png")).convert_alpha()

screen.blit(fg, (0, 0))

pygame.display.update
