import pygame
import random
import math
import sys

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 1000, 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dubai Luxury Lifestyle - Pygame")
clock = pygame.time.Clock()

# Colors
NIGHT_TOP = (10, 14, 35)
NIGHT_BOTTOM = (35, 25, 65)
GOLD = (255, 215, 0)
DARK_GOLD = (218, 165, 32)
WHITE = (255, 255, 255)
CYAN_GLOW = (0, 240, 255)
SEA_BLUE = (12, 35, 75)
ROAD_GRAY = (30, 32, 38)
BUILDING_COLOR = (18, 22, 42)
BUILDING_LIGHT = (255, 235, 160)

# Fonts
font_title = pygame.font.SysFont("georgia", 28, bold=True)
font_ui = pygame.font.SysFont("arial", 16, bold=True)

# Generate Stars
stars = [
    [random.randint(0, WIDTH), random.randint(0, 350), random.randint(1, 3), random.uniform(0, 6.28)]
    for _ in range(70)
]

# Generate City Buildings (Left & Right of Burj Khalifa)
buildings = []
x_cursor = 0
while x_cursor < WIDTH:
    if 430 < x_cursor < 570:  # Leave center space for Burj Khalifa
        x_cursor += 20
        continue
    b_width = random.randint(45, 80)
    b_height = random.randint(140, 310)
    # Pre-generate lit windows
    windows = []
    for wy in range(470 - b_height + 15, 460, 18):
        for wx in range(x_cursor + 8, x_cursor + b_width - 10, 14):
            if random.random() > 0.35:
                windows.append((wx, wy))
    buildings.append({"x": x_cursor, "w": b_width, "h": b_height, "windows": windows})
    x_cursor += b_width + random.randint(5, 15)

# Moving Objects State
jet_x = -150
yacht_x = 1050
car_x = -200
net_worth = 150000000  # Starting at $150M
fireworks = []


def draw_gradient_sky():
    for y in range(470):
        ratio = y / 470
        r = int(NIGHT_TOP[0] * (1 - ratio) + NIGHT_BOTTOM[0] * ratio)
        g = int(NIGHT_TOP[1] * (1 - ratio) + NIGHT_BOTTOM[1] * ratio)
        b = int(NIGHT_TOP[2] * (1 - ratio) + NIGHT_BOTTOM[2] * ratio)
        pygame.draw.line(screen, (r, g, b), (0, y), (WIDTH, y))


def draw_burj_khalifa(tick):
    center_x = WIDTH // 2
    base_y = 470
    # Stepped tiers of Burj Khalifa
    tiers = [
        (76, 80),
        (60, 150),
        (46, 220),
        (34, 285),
        (22, 340),
        (12, 385),
        (5, 420),
    ]
    for w, h in tiers:
        rect = pygame.Rect(center_x - w // 2, base_y - h, w, h)
        pygame.draw.rect(screen, (25, 32, 60), rect)
        pygame.draw.rect(screen, CYAN_GLOW, rect, 1)

    # Spire
    pygame.draw.line(screen, WHITE, (center_x, base_y - 420), (center_x, base_y - 455), 2)

    # Blinking Beacon at the very top
    if (tick // 25) % 2 == 0:
        pygame.draw.circle(screen, GOLD, (center_x, base_y - 457), 5)
        pygame.draw.circle(screen, WHITE, (center_x, base_y - 457), 2)


def draw_private_jet(x, y):
    # Fuselage
    pygame.draw.ellipse(screen, WHITE, (x, y, 110, 22))
    # Gold luxury stripe
    pygame.draw.line(screen, GOLD, (x + 10, y + 12), (x + 100, y + 12), 3)
    # Tail fin
    pygame.draw.polygon(screen, GOLD, [(x + 5, y + 8), (x - 8, y - 14), (x + 25, y + 8)])
    # Wing
    pygame.draw.polygon(screen, (220, 220, 230), [(x + 45, y + 12), (x + 25, y + 28), (x + 65, y + 12)])
    # Cockpit window
    pygame.draw.ellipse(screen, CYAN_GLOW, (x + 88, y + 5, 14, 7))


def draw_luxury_yacht(x, y, tick):
    bob = math.sin(tick * 0.06) * 3
    y += bob
    # Hull
    pygame.draw.polygon(screen, WHITE, [(x, y), (x + 170, y), (x + 145, y + 25), (x + 15, y + 25)])
    # Gold trim
    pygame.draw.line(screen, GOLD, (x + 5, y + 5), (x + 165, y + 5), 3)
    # Upper Decks
    pygame.draw.rect(screen, (240, 240, 245), (x + 35, y - 14, 95, 14), border_radius=4)
    pygame.draw.rect(screen, (240, 240, 245), (x + 55, y - 24, 55, 10), border_radius=3)
    # Tinted Windows
    pygame.draw.rect(screen, (20, 30, 50), (x + 42, y - 10, 80, 5))


def draw_gold_supercar(x, y):
    # Sleek Supercar Body
    body_points = [
        (x, y + 18),
        (x + 15, y + 5),
        (x + 45, y + 3),
        (x + 75, y - 10),
        (x + 120, y - 10),
        (x + 145, y + 5),
        (x + 155, y + 18),
    ]
    pygame.draw.polygon(screen, GOLD, body_points)
    pygame.draw.polygon(screen, DARK_GOLD, body_points, 2)
    # Windshield
    pygame.draw.polygon(screen, (20, 25, 40), [(x + 78, y - 7), (x + 115, y - 7), (x + 132, y + 4), (x + 72, y + 4)])
    # Headlight beam
    pygame.draw.polygon(screen, (255, 255, 200), [(x + 153, y + 10), (x + 210, y + 2), (x + 210, y + 22)])
    # Wheels
    for wx in [x + 32, x + 122]:
        pygame.draw.circle(screen, (15, 15, 15), (wx, y + 19), 11)
        pygame.draw.circle(screen, GOLD, (wx, y + 19), 5)


def spawn_firework(pos):
    color = random.choice([GOLD, CYAN_GLOW, (255, 100, 180), WHITE])
    for _ in range(35):
        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(1.5, 5.0)
        fireworks.append({
            "x": pos[0],
            "y": pos[1],
            "vx": math.cos(angle) * speed,
            "vy": math.sin(angle) * speed,
            "life": random.randint(30, 55),
            "color": color,
        })


# Main Loop
tick = 0
running = True
while running:
    tick += 1
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            # Click anywhere in the sky to launch luxury fireworks!
            if event.pos[1] < 460:
                spawn_firework(event.pos)
                net_worth += 5000000

    # --- DRAWING ---
    draw_gradient_sky()

    # Twinkling Stars
    for s in stars:
        brightness = int(155 + 100 * math.sin(tick * 0.05 + s[3]))
        pygame.draw.circle(screen, (brightness, brightness, brightness), (s[0], s[1]), s[2])

    # City Skyline
    for b in buildings:
        pygame.draw.rect(screen, BUILDING_COLOR, (b["x"], 470 - b["h"], b["w"], b["h"]))
        for wx, wy in b["windows"]:
            pygame.draw.rect(screen, BUILDING_LIGHT, (wx, wy, 6, 9))

    # Burj Khalifa
    draw_burj_khalifa(tick)

    # Arabian Gulf Water
    pygame.draw.rect(screen, SEA_BLUE, (0, 470, WIDTH, 90))
    # Shimmering water reflections
    for i in range(18):
        rx = (i * 65 + tick * 2) % WIDTH
        ry = 480 + (i % 5) * 15
        pygame.draw.line(screen, CYAN_GLOW, (rx, ry), (rx + 25, ry), 1)

    # Luxury Yacht
    yacht_x -= 0.8
    if yacht_x < -200:
        yacht_x = WIDTH + 50
    draw_luxury_yacht(yacht_x, 505, tick)

    # Sheikh Zayed Coastal Highway
    pygame.draw.rect(screen, ROAD_GRAY, (0, 560, WIDTH, 90))
    pygame.draw.line(screen, GOLD, (0, 562), (WIDTH, 562), 3)
    # Dashed road lines
    for lx in range(-40, WIDTH + 40, 60):
        offset_x = (lx - tick * 6) % (WIDTH + 60) - 40
        pygame.draw.rect(screen, WHITE, (offset_x, 603, 30, 4))

    # Gold Supercar
    car_x += 5.5
    if car_x > WIDTH + 100:
        car_x = -200
        net_worth += 1000000
    draw_gold_supercar(car_x, 578)

    # Private Jet
    jet_x += 2.2
    if jet_x > WIDTH + 150:
        jet_x = -180
    draw_private_jet(jet_x, 110)

    # Update & Draw Fireworks
    for fw in fireworks[:]:
        fw["x"] += fw["vx"]
        fw["y"] += fw["vy"]
        fw["vy"] += 0.05  # slight gravity
        fw["life"] -= 1
        if fw["life"] <= 0:
            fireworks.remove(fw)
        else:
            pygame.draw.circle(screen, fw["color"], (int(fw["x"]), int(fw["y"])), 3)

    # --- LUXURY HUD / UI ---
    title_surf = font_title.render("DUBAI LUXURY LIFESTYLE", True, GOLD)
    screen.blit(title_surf, (25, 20))

    net_worth += 1250  # Passive income ticker
    nw_surf = font_ui.render(f"NET WORTH: ${net_worth:,}", True, WHITE)
    hint_surf = font_ui.render("Click anywhere in the sky to launch fireworks!", True, CYAN_GLOW)
    screen.blit(nw_surf, (25, 58))
    screen.blit(hint_surf, (25, 82))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
