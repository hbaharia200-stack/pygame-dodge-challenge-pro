import pygame
import random
import sys

# 1. Kuanzisha Pygame
pygame.init()

# 2. Vipimo vya Screen na Rangi
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mchezo wa Kukwepa Madumu PRO (Mouse + Keyboard)")

WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
BLACK = (0, 0, 0)

# 3. Mipangilio ya Player (Mchezaji)
player_size = 50
player_x = WIDTH // 2
player_y = HEIGHT - player_size - 10
player_speed = 10  # Tuliongeza speed kidogo ili keyboard iweze kukimbizana na maadui wawili

# 4. Mipangilio ya Adui wa Kwanza (Enemy 1)
enemy1_size = 50
enemy1_x = random.randint(0, WIDTH - enemy1_size)
enemy1_y = -enemy1_size
enemy1_speed = 5

# Mipangilio ya Adui wa Pili (Enemy 2)
enemy2_size = 50
enemy2_x = random.randint(0, WIDTH - enemy2_size)
enemy2_y = -enemy2_size - 200  
enemy2_speed = 6

# Score na Muda
score = 0
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 30)
font_large = pygame.font.SysFont("Arial", 60)

def reset_game():
    global player_x, enemy1_y, enemy1_x, enemy2_y, enemy2_x, enemy1_speed, enemy2_speed, score
    player_x = WIDTH // 2
    enemy1_x = random.randint(0, WIDTH - enemy1_size)
    enemy1_y = -enemy1_size
    enemy2_x = random.randint(0, WIDTH - enemy2_size)
    enemy2_y = -enemy2_size - 200
    enemy1_speed = 5
    enemy2_speed = 6
    score = 0

# Game Loop Kuu
running = True
game_over = False

while running:
    clock.tick(60)
    
    # Kupokea matukio (Events)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        # 1. UDHIBITI WA MOUSE (Utafanya kazi TU pale mouse inaposogezwa)
        if event.type == pygame.MOUSEMOTION and not game_over:
            mouse_x, mouse_y = event.pos
            player_x = mouse_x - (player_size // 2)
        
        # Kusoma vibonyezo vikiwa kwenye skrini ya Game Over
        if event.type == pygame.KEYDOWN and game_over:
            if event.key == pygame.K_r:  
                reset_game()
                game_over = False
            elif event.key == pygame.K_q:  
                running = False

    if not game_over:
        # --- 2. UDHIBITI WA KEYBOARD (Unafanya kazi muda wowote ukibonyeza arrows) ---
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player_x -= player_speed
        if keys[pygame.K_RIGHT]:
            player_x += player_speed

        # Kuzuia mchezaji asitoke nje ya mipaka ya screen (Kushoto na Kulia)
        if player_x < 0:
            player_x = 0
        if player_x > WIDTH - player_size:
            player_x = WIDTH - player_size

        # Kusogeza maadui wote wawili chini
        enemy1_y += enemy1_speed
        enemy2_y += enemy2_speed
        
        # Adui wa kwanza akifika chini kabisa
        if enemy1_y > HEIGHT:
            enemy1_y = -enemy1_size
            enemy1_x = random.randint(0, WIDTH - enemy1_size)
            score += 1
            if score % 5 == 0:
                enemy1_speed += 1

        # Adui wa pili akifika chini kabisa
        if enemy2_y > HEIGHT:
            enemy2_y = -enemy2_size
            enemy2_x = random.randint(0, WIDTH - enemy2_size)
            score += 1
            if score % 5 == 0:
                enemy2_speed += 1

        # Tengeneza rects kwa ajili ya kuangalia migongano
        player_rect = pygame.Rect(player_x, player_y, player_size, player_size)
        enemy1_rect = pygame.Rect(enemy1_x, enemy1_y, enemy1_size, enemy1_size)
        enemy2_rect = pygame.Rect(enemy2_x, enemy2_y, enemy2_size, enemy2_size)
        
        # Angalia migongano
        if player_rect.colliderect(enemy1_rect) or player_rect.colliderect(enemy2_rect):
            game_over = True

    # --- KUCHORA KWENYE SCREEN ---
    screen.fill(BLACK)

    if not game_over:
        # Chora Player (Bluu)
        pygame.draw.rect(screen, BLUE, player_rect)

        # Chora Maadui (Nyekundu)
        pygame.draw.rect(screen, RED, enemy1_rect)
        pygame.draw.rect(screen, RED, enemy2_rect)

        # Chora Score
        score_text = font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_text, (10, 10))
    else:
        # Skrini ya Game Over
        go_text = font_large.render("GAME OVER", True, RED)
        final_score_text = font.render(f"Score Yako: {score}", True, WHITE)
        restart_text = font.render("Bonyeza 'R' Kuanza Upya au 'Q' Kutoka", True, WHITE)
        
        screen.blit(go_text, (WIDTH // 2 - 150, HEIGHT // 2 - 80))
        screen.blit(final_score_text, (WIDTH // 2 - 80, HEIGHT // 2))
        screen.blit(restart_text, (WIDTH // 2 - 220, HEIGHT // 2 + 60))

    pygame.display.update()

pygame.quit()
sys.exit()