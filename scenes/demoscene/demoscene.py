import math

FPS = 12
clock = pygame.time.Clock()
clock.tick(FPS)

fg = pygame.image.load(os.path.join(scene_dir, "triangles.png")).convert_alpha()

fg_width = fg.get_width()
tiles = math.ceil(SCREEN_WIDTH / fg_width) + 1

scroll = globals().get("scroll", 0)

for i in range(0, tiles):
    screen.blit(fg, (i * fg_width + scroll, 0))

scroll -= 5

if abs(scroll) > fg_width:
    scroll = 0

globals()["scroll"] = scroll

pygame.display.update
