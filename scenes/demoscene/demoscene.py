import math

FPS = 3
clock = pygame.time.Clock()
clock.tick(FPS)

# god this code looks horrendous.. i don't know how to shorten this.
fg = pygame.image.load(os.path.join(scene_dir, "triangles.png")).convert_alpha()
fg = pygame.transform.scale(fg, (int(fg.get_width() * (SCREEN_HEIGHT / fg.get_height())), SCREEN_HEIGHT))
fg_width = fg.get_width()

mg1 = pygame.image.load(os.path.join(scene_dir, "mg1.png")).convert_alpha()
mg2 = pygame.image.load(os.path.join(scene_dir, "mg2.png")).convert_alpha()
mg3 = pygame.image.load(os.path.join(scene_dir, "mg3.png")).convert_alpha()
mg1 = pygame.transform.scale(mg1, (int(mg1.get_width() * (SCREEN_HEIGHT / mg1.get_height())), SCREEN_HEIGHT))
mg2 = pygame.transform.scale(mg2, (int(mg2.get_width() * (SCREEN_HEIGHT / mg2.get_height())), SCREEN_HEIGHT))
mg3 = pygame.transform.scale(mg3, (int(mg3.get_width() * (SCREEN_HEIGHT / mg3.get_height())), SCREEN_HEIGHT))
mg_list = [mg1, mg2, mg3]

bg1 = pygame.image.load(os.path.join(scene_dir, "bg1.png")).convert_alpha()
bg1 = pygame.transform.scale(bg1, (int(bg1.get_width() * (SCREEN_HEIGHT / bg1.get_height())), SCREEN_HEIGHT))

screen.fill((0, 0, 0))

# background elements
screen.blit(bg1)

# midground elements
i = (pygame.time.get_ticks() // FPS) % len(mg_list) 
screen.blit(mg_list[i])

# foreground elements
tiles = math.ceil(SCREEN_WIDTH / fg_width) + 1
scroll = globals().get("scroll", 0)

for i in range(0, tiles):
    screen.blit(fg, (i * fg_width + scroll, 0))

scroll -= 5

if abs(scroll) > fg_width:
    scroll = 0

globals()["scroll"] = scroll

pygame.display.update
