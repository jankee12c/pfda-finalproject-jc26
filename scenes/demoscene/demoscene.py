import math
import time

FPS = 6
clock = pygame.time.Clock()
dt = clock.tick(FPS)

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

an0 = pygame.image.load(os.path.join(scene_dir, "an0.png")).convert_alpha()
an1 = pygame.image.load(os.path.join(scene_dir, "an1.png")).convert_alpha()
an2 = pygame.image.load(os.path.join(scene_dir, "an2.png")).convert_alpha()
an3 = pygame.image.load(os.path.join(scene_dir, "an3.png")).convert_alpha()
an4 = pygame.image.load(os.path.join(scene_dir, "an4.png")).convert_alpha()
an0 = pygame.transform.scale(an0, (int(an0.get_width() * (SCREEN_HEIGHT / an0.get_height())), SCREEN_HEIGHT))
an1 = pygame.transform.scale(an1, (int(an1.get_width() * (SCREEN_HEIGHT / an1.get_height())), SCREEN_HEIGHT))
an2 = pygame.transform.scale(an2, (int(an2.get_width() * (SCREEN_HEIGHT / an2.get_height())), SCREEN_HEIGHT))
an3 = pygame.transform.scale(an3, (int(an3.get_width() * (SCREEN_HEIGHT / an3.get_height())), SCREEN_HEIGHT))
an4 = pygame.transform.scale(an4, (int(an4.get_width() * (SCREEN_HEIGHT / an4.get_height())), SCREEN_HEIGHT))
an_list = [an0, an1, an2, an3, an4]

screen.fill((0, 0, 0))

# background element
screen.blit(bg1)

# comet animation
frame = getattr(skipf_button, "frame", 5)
if frame < len(an_list):
    screen.blit(an_list[frame], (0, 0))
    skipf_button.frame = frame + 1

# midground elements
in_m = (pygame.time.get_ticks() // FPS) % len(mg_list) 
screen.blit(mg_list[in_m])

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
