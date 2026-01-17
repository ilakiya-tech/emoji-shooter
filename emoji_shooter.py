import pygame
import random

# Initialize Pygame
pygame.init()

# Game settings
WIDTH, HEIGHT = 1200, 800
FPS = 60
TIME_LIMIT = 60
EMOJI_SIZE = 85

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
DARK_GRAY = (30, 30, 30)
GOLD = (255, 215, 0)
RED = (220, 20, 60)
LIGHT_BLUE = (135, 206, 235)
BG_COLOR = (240, 248, 255)

# Fonts
font_large = pygame.font.SysFont("Arial", 64, bold=True)
font_medium = pygame.font.SysFont("Arial", 40, bold=True)
font_small = pygame.font.SysFont("Arial", 24)
font_title = pygame.font.SysFont("Arial", 80, bold=True)

# Emoji data with actual image files
EMOJI_DATA = {
    'laugh': {'points': 1, 'file': 'emoji_laugh.png', 'weight': 5},
    'smile': {'points': 1, 'file': 'emoji_smile.png', 'weight': 5},
    'cool': {'points': 2, 'file': 'emoji_cool.png', 'weight': 3},
    'angry': {'points': 3, 'file': 'emoji_angry.png', 'weight': 2},
    'shocked': {'points': 5, 'file': 'emoji_schocked.png', 'weight': 1},
    'party': {'points': 10, 'file': 'emoji_party.png', 'weight': 1},
}

# Load emoji images
emoji_images = {}
for emoji_key, data in EMOJI_DATA.items():
    try:
        img = pygame.image.load(data['file'])
        img = pygame.transform.scale(img, (EMOJI_SIZE, EMOJI_SIZE))
        emoji_images[emoji_key] = img
        print(f"✓ Loaded {data['file']}")
    except Exception as e:
        print(f"✗ Could not load {data['file']}: {e}")

# Screen setup
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🎮 Emoji Shooter - Ultimate Edition")
clock = pygame.time.Clock()

# Game variables
score = 0
combo_count = 0
max_combo = 0
last_click_time = 0
emojis = []
particles = []
last_spawn_time = 0
running = True
game_over = False
escaped_emojis = 0
start_time = pygame.time.get_ticks()
difficulty_multiplier = 1.0

# Particle class
class Particle:
    def __init__(self, x, y, vx, vy, lifetime, text="", color=GOLD):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.lifetime = lifetime
        self.age = 0
        self.text = text
        self.color = color

    def update(self, dt):
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.age += dt

    def draw(self):
        alpha = max(0, 1 - self.age / self.lifetime)
        if self.text:
            text_surf = font_medium.render(self.text, True, self.color)
            text_surf.set_alpha(int(255 * alpha))
            screen.blit(text_surf, (int(self.x), int(self.y)))
        else:
            color = tuple(int(c * alpha) for c in self.color)
            pygame.draw.circle(screen, color, (int(self.x), int(self.y)), 5)

    def is_alive(self):
        return self.age < self.lifetime

# Emoji class
class Emoji:
    def __init__(self, emoji_type, x, y, speed_x, speed_y):
        self.emoji_type = emoji_type
        self.x = x
        self.y = y
        self.speed_x = speed_x
        self.speed_y = speed_y
        self.size = EMOJI_SIZE
        self.points = EMOJI_DATA[emoji_type]['points']
        self.image = emoji_images.get(emoji_type)

    def update(self, dt):
        self.x += self.speed_x * dt
        self.y += self.speed_y * dt

        # Bounce off walls
        if self.x <= 0 or self.x >= WIDTH - self.size:
            self.speed_x = -self.speed_x
            self.x = max(0, min(WIDTH - self.size, self.x))
        if self.y <= 0 or self.y >= HEIGHT - 120:
            self.speed_y = -self.speed_y
            self.y = max(0, min(HEIGHT - 120, self.y))

    def draw(self):
        center_x = int(self.x + self.size // 2)
        center_y = int(self.y + self.size // 2)
        
        # Draw glow effect
        pygame.draw.circle(screen, LIGHT_BLUE, (center_x, center_y), int(self.size // 2) + 12, 4)
        
        # Draw image
        if self.image:
            screen.blit(self.image, (int(self.x), int(self.y)))
        
        # Draw points badge
        badge_color = RED if self.points >= 5 else GOLD if self.points >= 2 else (100, 200, 100)
        pygame.draw.circle(screen, badge_color, (center_x + 35, center_y - 35), 22)
        pygame.draw.circle(screen, WHITE, (center_x + 35, center_y - 35), 20)
        points_text = font_small.render(str(self.points), True, badge_color)
        screen.blit(points_text, (center_x + 30, center_y - 42))

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)

    def is_escaped(self):
        return self.y > HEIGHT

# Spawn emoji function
def spawn_emoji():
    weights = [EMOJI_DATA[e]['weight'] for e in EMOJI_DATA.keys()]
    emoji_type = random.choices(list(EMOJI_DATA.keys()), weights=weights, k=1)[0]
    
    x = random.randint(0, WIDTH - EMOJI_SIZE)
    y = random.randint(-150, 0)
    
    base_speed = 150 + difficulty_multiplier * 150
    speed_x = random.uniform(-base_speed * 0.6, base_speed * 0.6)
    speed_y = random.uniform(base_speed * 0.4, base_speed * 1.2)
    
    return Emoji(emoji_type, x, y, speed_x, speed_y)

# Draw UI
def draw_ui(remaining_time):
    # Top bar background
    pygame.draw.rect(screen, DARK_GRAY, (0, 0, WIDTH, 80))
    pygame.draw.line(screen, GOLD, (0, 80), (WIDTH, 80), 3)
    
    # Score
    score_text = font_medium.render(f"Score: {score}", True, GOLD)
    screen.blit(score_text, (30, 20))
    
    # Timer
    timer_color = RED if remaining_time < 10 else LIGHT_BLUE
    timer_text = font_medium.render(f"⏱ {max(0, remaining_time)}s", True, timer_color)
    timer_rect = timer_text.get_rect(right=WIDTH - 30, top=20)
    screen.blit(timer_text, timer_rect)
    
    # Combo in center
    if combo_count > 1:
        combo_text = font_large.render(f"x{combo_count}", True, GOLD)
        combo_rect = combo_text.get_rect(center=(WIDTH // 2, 30))
        pygame.draw.rect(screen, RED, combo_rect.inflate(30, 20), 0, 5)
        screen.blit(combo_text, combo_rect)
    
    # Bottom info bar
    pygame.draw.rect(screen, DARK_GRAY, (0, HEIGHT - 70, WIDTH, 70))
    pygame.draw.line(screen, GOLD, (0, HEIGHT - 70), (WIDTH, HEIGHT - 70), 3)
    
    escaped_color = RED if escaped_emojis >= 8 else WHITE
    escaped_text = font_small.render(f"Escaped: {escaped_emojis}/10", True, escaped_color)
    screen.blit(escaped_text, (30, HEIGHT - 55))
    
    diff_text = font_small.render(f"Difficulty: {difficulty_multiplier:.1f}x", True, LIGHT_BLUE)
    diff_rect = diff_text.get_rect(right=WIDTH - 30, top=HEIGHT - 55)
    screen.blit(diff_text, diff_rect)
    
    max_combo_text = font_small.render(f"Best Combo: x{max_combo}", True, GOLD)
    max_combo_rect = max_combo_text.get_rect(center=(WIDTH // 2, HEIGHT - 55))
    screen.blit(max_combo_text, max_combo_rect)

# Game over screen
def draw_game_over():
    overlay = pygame.Surface((WIDTH, HEIGHT))
    overlay.set_alpha(220)
    overlay.fill(BLACK)
    screen.blit(overlay, (0, 0))
    
    game_over_text = font_title.render("GAME OVER!", True, RED)
    game_over_rect = game_over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 150))
    pygame.draw.rect(screen, GOLD, game_over_rect.inflate(40, 40), 3, 10)
    screen.blit(game_over_text, game_over_rect)
    
    final_score_text = font_large.render(f"Final Score: {score}", True, LIGHT_BLUE)
    screen.blit(final_score_text, (WIDTH // 2 - final_score_text.get_width() // 2, HEIGHT // 2 - 20))
    
    stats_text = font_medium.render(f"Best Combo: x{max_combo} | Escaped: {escaped_emojis}/10", True, WHITE)
    screen.blit(stats_text, (WIDTH // 2 - stats_text.get_width() // 2, HEIGHT // 2 + 60))
    
    restart_text = font_small.render("Close the window to exit", True, GOLD)
    screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, HEIGHT // 2 + 150))

# Main game loop
while running:
    dt = clock.tick(FPS) / 1000.0
    screen.fill(BG_COLOR)
    
    if game_over:
        draw_game_over()
        pygame.display.flip()
        continue
    
    current_time = (pygame.time.get_ticks() - start_time) / 1000.0
    remaining_time = int(TIME_LIMIT - current_time)
    
    # Difficulty scaling
    difficulty_multiplier = 1.0 + (current_time / TIME_LIMIT) * 2.0
    spawn_interval = max(0.6, 1.8 - (current_time / TIME_LIMIT) * 1.0)
    
    # Spawn emojis
    if current_time - last_spawn_time >= spawn_interval:
        emojis.append(spawn_emoji())
        last_spawn_time = current_time
    
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            for emoji_obj in emojis[:]:
                if emoji_obj.get_rect().collidepoint(mouse_x, mouse_y):
                    points = emoji_obj.points
                    score += points
                    
                    # Combo system
                    current_click_time = pygame.time.get_ticks()
                    if current_click_time - last_click_time <= 1500:
                        combo_count += 1
                        score += combo_count * 3
                    else:
                        combo_count = 1
                    
                    max_combo = max(max_combo, combo_count)
                    last_click_time = current_click_time
                    
                    # Particle effects
                    for _ in range(8):
                        vx = random.uniform(-300, 300)
                        vy = random.uniform(-400, -50)
                        particles.append(Particle(emoji_obj.x + EMOJI_SIZE // 2, emoji_obj.y + EMOJI_SIZE // 2, vx, vy, 0.6))
                    
                    # Score popup
                    popup_text = f"+{points}"
                    if combo_count > 1:
                        popup_text += f" (x{combo_count})"
                    particles.append(Particle(emoji_obj.x, emoji_obj.y, 0, -150, 1.0, popup_text, GOLD))
                    
                    emojis.remove(emoji_obj)
                    break
    
    # Update emojis
    for emoji_obj in emojis[:]:
        emoji_obj.update(dt)
        if emoji_obj.is_escaped():
            emojis.remove(emoji_obj)
            escaped_emojis += 1
    
    # Update particles
    for particle in particles[:]:
        particle.update(dt)
        if not particle.is_alive():
            particles.remove(particle)
    
    # Draw emojis
    for emoji_obj in sorted(emojis, key=lambda e: e.y):
        emoji_obj.draw()
    
    # Draw particles
    for particle in particles:
        particle.draw()
    
    # Draw UI
    draw_ui(remaining_time)
    
    # Check game over
    if remaining_time <= 0 or escaped_emojis >= 10:
        game_over = True
    
    pygame.display.flip()

pygame.quit()
print(f"\n{'='*50}")
print(f"GAME OVER!")
print(f"Final Score: {score}")
print(f"Best Combo: x{max_combo}")
print(f"Escaped: {escaped_emojis}/10")
print(f"{'='*50}\n")