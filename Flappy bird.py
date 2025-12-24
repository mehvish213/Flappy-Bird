# Flappy Bird – Full Enhanced Version with High Score
import pygame
import random
import os
import sys

pygame.init()

# ----------------------------- SETTINGS ----------------------------- #
WIDTH, HEIGHT = 1000, 1000
WIN = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN)
pygame.display.set_caption("Flappy Bird - Enhanced")

FONT = pygame.font.SysFont("Arial", 40)
SMALL = pygame.font.SysFont("Arial", 28)
CLOCK = pygame.time.Clock()

# ----------------------------- HIGHSCORE ----------------------------- #
HIGHSCORE_FILE = "highscore.txt"

def load_highscore():
    if os.path.exists(HIGHSCORE_FILE):
        with open(HIGHSCORE_FILE, "r") as f:
            return int(f.read())
    return 0

def save_highscore(score):
    with open(HIGHSCORE_FILE, "w") as f:
        f.write(str(score))

# ----------------------------- DIFFICULTY ----------------------------- #
LEVELS = {
    "Easy": {"pipe_gap": 220, "speed": 4},
    "Medium": {"pipe_gap": 180, "speed": 5},
    "Hard": {"pipe_gap": 150, "speed": 6}
}
current_level = "Easy"

# ----------------------------- CLOUD CLASS ----------------------------- #
class Cloud:
    def __init__(self):
        self.x = random.randint(0, WIDTH)
        self.y = random.randint(20, 200)
        self.speed = random.uniform(0.5, 1.2)

    def move(self):
        self.x -= self.speed
        if self.x < -150:
            self.x = WIDTH + 50
            self.y = random.randint(20, 200)

    def draw(self):
        pygame.draw.ellipse(WIN, (255,255,255), (self.x, self.y, 120, 60))
        pygame.draw.ellipse(WIN, (255,255,255), (self.x+40, self.y-20, 100, 50))
        pygame.draw.ellipse(WIN, (255,255,255), (self.x+70, self.y+10, 130, 70))

# ----------------------------- DAY/NIGHT ----------------------------- #
def get_background_color(time):
    if time < 300:
        return (135, 206, 250)   # morning
    elif time < 600:
        return (255, 160, 100)   # evening
    else:
        return (20, 30, 70)      # night

# ----------------------------- BIRD ----------------------------- #
def draw_bird(x, y):
    pygame.draw.ellipse(WIN, (255,230,0), (x, y, 40, 30))
    pygame.draw.circle(WIN, (255,200,0), (x+35, y+15), 15)
    pygame.draw.circle(WIN, (0,0,0), (x+42, y+10), 4)
    pygame.draw.polygon(WIN, (255,100,0),
                        [(x+50,y+15),(x+65,y+20),(x+50,y+25)])
    pygame.draw.polygon(WIN, (255,255,200),
                        [(x+20,y-5),(x+30,y-15),(x+40,y-5)])

# ----------------------------- PIPE ----------------------------- #
class Pipe:
    def __init__(self, x, gap, speed):
        self.x = x
        self. gap = gap
        self.speed = speed
        self.top_height = random.randint(50, HEIGHT-250)
        self.bottom_height = HEIGHT - (self.top_height + gap)

    def move(self):
        self.x -= self.speed

    def draw(self):
        pygame.draw.rect(WIN, (0,150,0), (self.x, 0, 70, self.top_height))
        pygame.draw.rect(WIN, (0,150,0),
                         (self.x, HEIGHT-self.bottom_height, 70, self.bottom_height))

    def collide(self, bird_rect):
        top = pygame.Rect(self.x, 0, 70, self.top_height)
        bottom = pygame.Rect(self.x, HEIGHT-self.bottom_height, 70, self.bottom_height)
        return bird_rect.colliderect(top) or bird_rect.colliderect(bottom)

# ----------------------------- MAIN GAME ----------------------------- #
def main_game():
    gap = LEVELS[current_level]["pipe_gap"]
    speed = LEVELS[current_level]["speed"]

    bird_x, bird_y = 200, HEIGHT//2
    bird_vel = 0
    gravity = 0.5

    pipes = [Pipe(WIDTH, gap, speed)]
    clouds = [Cloud() for _ in range(4)]

    score = 0
    highscore = load_highscore()
    time_cycle = 0

    while True:
        CLOCK.tick(60)
        time_cycle = (time_cycle + 1) % 900

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return
                if event.key == pygame.K_SPACE:
                    bird_vel = -7

        bird_vel += gravity
        bird_y += bird_vel
        bird_rect = pygame.Rect(bird_x, bird_y, 40, 30)

        if bird_y < 0 or bird_y > HEIGHT-30:
            if score > highscore:
                save_highscore(score)
            return score

        for c in clouds:
            c.move()

        for p in pipes[:]:
            p.move()
            if p.x < -80:
                pipes.remove(p)
                pipes.append(Pipe(WIDTH, gap, speed))
                score += 1

            if p.collide(bird_rect):
                if score > highscore:
                    save_highscore(score)
                return score

        # DRAW
        WIN.fill(get_background_color(time_cycle))

        for c in clouds:
            c.draw()

        pygame.draw.rect(WIN, (34,139,34), (0, HEIGHT-40, WIDTH, 40))
        draw_bird(bird_x, bird_y)

        for p in pipes:
            p.draw()

        WIN.blit(FONT.render(f"Score: {score}", True, (0,0,0)), (20,20))
        WIN.blit(SMALL.render(f"High Score: {load_highscore()}", True, (0,0,0)), (20,60))

        pygame.display.update()

# ----------------------------- GAME OVER ----------------------------- #
def game_over(score):
    while True:
        WIN.fill((0,0,0))
        WIN.blit(FONT.render("GAME OVER", True, (255,0,0)),
                 (WIDTH//2-120,150))
        WIN.blit(SMALL.render(f"Score: {score}", True, (255,255,255)),
                 (WIDTH//2-80,230))
        WIN.blit(SMALL.render(f"High Score: {load_highscore()}", True, (255,255,0)),
                 (WIDTH//2-100,270))
        WIN.blit(SMALL.render("Press SPACE for Menu", True, (200,200,200)),
                 (WIDTH//2-140,330))
        pygame.display.update()

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE:
                return

# ----------------------------- MENU ----------------------------- #
def menu():
    global current_level
    while True:
        WIN.fill((50,150,250))
        WIN.blit(FONT.render("FLAPPY BIRD - ENHANCED", True, (255,255,255)),
                 (WIDTH//2-260,80))
        WIN.blit(SMALL.render("SPACE: Play | ESC: Quit", True, (255,255,255)),
                 (WIDTH//2-160,150))
        WIN.blit(SMALL.render(f"High Score: {load_highscore()}", True, (255,255,0)),
                 (WIDTH//2-120,190))

        y = 260
        for i,lvl in enumerate(LEVELS):
            WIN.blit(SMALL.render(f"Press {i+1} for {lvl}", True, (255,255,255)),
                     (WIDTH//2-120,y))
            y += 40

        WIN.blit(SMALL.render(f"Current Level: {current_level}", True, (255,255,0)),
                 (WIDTH//2-140,420))
        pygame.display.update()

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_ESCAPE:
                    pygame.quit(); sys.exit()
                if e.key == pygame.K_SPACE:
                    game_over(main_game())
                if e.key == pygame.K_1: current_level="Easy"
                if e.key == pygame.K_2: current_level="Medium"
                if e.key == pygame.K_3: current_level="Hard"

# ----------------------------- START ----------------------------- #
menu()
