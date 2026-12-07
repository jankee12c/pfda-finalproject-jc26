import math

FPS = 12
clock = pygame.time.Clock()
clock.tick(FPS)

fg = pygame.image.load(os.path.join(scene_dir, "triangles.png")).convert_alpha()
fg = pygame.transform.scale(fg, (int(fg.get_width() * (SCREEN_HEIGHT / fg.get_height())), SCREEN_HEIGHT))
fg_width = fg.get_width()
mg1 = pygame.image.load(os.path.join(scene_dir, "mg1.png")).convert_alpha()
mg2 = pygame.image.load(os.path.join(scene_dir, "mg2.png")).convert_alpha()
mg3 = pygame.image.load(os.path.join(scene_dir, "mg3.png")).convert_alpha()
tiles = math.ceil(SCREEN_WIDTH / fg_width) + 1



scroll = globals().get("scroll", 0)

for i in range(0, tiles):
    screen.blit(fg, (i * fg_width + scroll, 0))

scroll -= 5

if abs(scroll) > fg_width:
    scroll = 0

globals()["scroll"] = scroll

pygame.display.update
