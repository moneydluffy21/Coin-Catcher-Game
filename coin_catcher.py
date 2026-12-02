import pygame
import random
import sys

# Coin Catcher - beginner-friendly Pygame prototype
pygame.init()

WIDTH, HEIGHT = 800, 600
FPS = 60
GAME_DURATION = 60

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Coin Catcher")
clock = pygame.time.Clock()

# Colors
BG = (20, 28, 48)
PANEL = (31, 43, 68)
WHITE = (245, 247, 255)
GOLD = (255, 204, 51)
RED = (235, 80, 80)
BLUE = (70, 170, 245)
GREEN = (85, 210, 145)
MUTED = (175, 188, 210)

font = pygame.font.Font(None, 36)
small_font = pygame.font.Font(None, 26)
large_font = pygame.font.Font(None, 72)

basket = pygame.Rect(WIDTH // 2 - 55, HEIGHT - 75, 110, 28)
basket_speed = 7

items = []
spawn_timer = 0
score = 0
lives = 3
time_left = GAME_DURATION
game_state = "menu"  # menu, playing, game_over
last_second = 0

def draw_text(text, font_obj, color, x, y, center=True):
    image = font_obj.render(text, True, color)
    rect = image.get_rect()
    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    screen.blit(image, rect)

def reset_game():
    global items, score, lives, time_left, spawn_timer, game_state, basket
    items = []
    score = 0
    lives = 3
    time_left = GAME_DURATION
    spawn_timer = 0
    basket.x = WIDTH // 2 - basket.width // 2
    game_state = "playing"

def spawn_item():
    kind = "bomb" if random.random() < 0.22 else "coin"
    radius = 15 if kind == "coin" else 17
    x = random.randint(radius, WIDTH - radius)
    speed = random.randint(3, 6) if kind == "coin" else random.randint(4, 7)
    items.append({"x": x, "y": -25, "radius": radius, "speed": speed, "kind": kind})

def draw_background():
    screen.fill(BG)
    # Subtle decorative stars
    for x, y in [(70, 90), (180, 170), (690, 120), (600, 260), (100, 340), (730, 430)]:
        pygame.draw.circle(screen, (55, 72, 105), (x, y), 2)

def draw_basket():
    pygame.draw.rect(screen, BLUE, basket, border_radius=8)
    pygame.draw.rect(screen, WHITE, (basket.x + 8, basket.y + 5, basket.width - 16, 4), border_radius=2)

def draw_items():
    for item in items:
        color = GOLD if item["kind"] == "coin" else RED
        pygame.draw.circle(screen, color, (int(item["x"]), int(item["y"])), item["radius"])
        if item["kind"] == "coin":
            pygame.draw.circle(screen, (255, 235, 150), (int(item["x"]), int(item["y"])), 7, 3)
        else:
            pygame.draw.line(screen, WHITE, (item["x"] - 7, item["y"] - 7),
                             (item["x"] + 7, item["y"] + 7), 3)
            pygame.draw.line(screen, WHITE, (item["x"] + 7, item["y"] - 7),
                             (item["x"] - 7, item["y"] + 7), 3)

def draw_hud():
    pygame.draw.rect(screen, PANEL, (15, 15, WIDTH - 30, 48), border_radius=12)
    draw_text(f"Score: {score}", small_font, WHITE, 32, 27, center=False)
    draw_text(f"Lives: {lives}", small_font, GREEN if lives > 1 else RED, 350, 27, center=False)
    draw_text(f"Time: {time_left}", small_font, WHITE, WIDTH - 145, 27, center=False)

def draw_button_hint():
    draw_text("Move: A / D or LEFT / RIGHT", small_font, MUTED, WIDTH // 2, HEIGHT - 25)

def update_game(dt):
    global spawn_timer, score, lives, time_left, game_state

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        basket.x -= basket_speed
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        basket.x += basket_speed
    basket.x = max(0, min(WIDTH - basket.width, basket.x))

    spawn_timer += dt
    if spawn_timer >= 0.75:
        spawn_item()
        spawn_timer = 0

    for item in items[:]:
        item["y"] += item["speed"]
        item_rect = pygame.Rect(item["x"] - item["radius"], item["y"] - item["radius"],
                                item["radius"] * 2, item["radius"] * 2)
        if item_rect.colliderect(basket):
            if item["kind"] == "coin":
                score += 10
            else:
                lives -= 1
            items.remove(item)
        elif item["y"] - item["radius"] > HEIGHT:
            if item["kind"] == "coin":
                # Missing a coin has no penalty in this beginner prototype.
                pass
            items.remove(item)

    elapsed = (pygame.time.get_ticks() - game_start_ticks) // 1000
    time_left = max(0, GAME_DURATION - int(elapsed))
    if lives <= 0 or time_left <= 0:
        game_state = "game_over"

def draw_menu():
    draw_background()
    draw_text("COIN CATCHER", large_font, GOLD, WIDTH // 2, 180)
    draw_text("Catch coins. Avoid bombs. Get the highest score!", font, WHITE, WIDTH // 2, 250)
    draw_text("Move with LEFT / RIGHT or A / D", small_font, MUTED, WIDTH // 2, 315)
    draw_text("Press SPACE to start", font, GREEN, WIDTH // 2, 400)

def draw_game_over():
    draw_background()
    draw_text("GAME OVER", large_font, GOLD, WIDTH // 2, 190)
    draw_text(f"Your final score: {score}", font, WHITE, WIDTH // 2, 275)
    draw_text("Press R to play again  |  ESC to quit", small_font, MUTED, WIDTH // 2, 355)

running = True
game_start_ticks = 0

while running:
    dt = clock.tick(FPS) / 1000.0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif game_state == "menu" and event.key == pygame.K_SPACE:
                reset_game()
                game_start_ticks = pygame.time.get_ticks()
            elif game_state == "game_over" and event.key == pygame.K_r:
                reset_game()
                game_start_ticks = pygame.time.get_ticks()

    if game_state == "menu":
        draw_menu()
    elif game_state == "playing":
        update_game(dt)
        draw_background()
        draw_hud()
        draw_items()
        draw_basket()
        draw_button_hint()
    else:
        draw_game_over()

    pygame.display.flip()

pygame.quit()
sys.exit()
