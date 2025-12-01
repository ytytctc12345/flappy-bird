import pygame
import sys
import random

pygame.init()

pipe_img = pygame.image.load("pipe.png")
pipe_img = pygame.transform.scale(pipe_img, (60, 400))
pipe_img_top = pygame.transform.flip(pipe_img, False, True)
bird_img = pygame.image.load("birdie.png")
bird_img = pygame.transform.scale(bird_img, (34, 24))  # scale to bird size

WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("tugas uas flappy bird")
clock = pygame.time.Clock()

font = pygame.font.SysFont("Arial", 28)

bird_y = HEIGHT // 2
bird_velocity = 0
bird_started = False
gravity = 0.5
pipes = []
pipe_gap = 170
pipe_speed = 5
score = 0
game_over_time = 0
game_state = "menu"  
ignore_next_click = False 
leaderboard_scores = []

play_button = pygame.Rect(100, 200, 150, 50)
leaderboard_button = pygame.Rect(100, 300, 150, 50)
quit_button = pygame.Rect(100, 400, 150, 50)
menu_button = pygame.Rect(150, HEIGHT//2 + 120, 100, 50)  
leaderboard_scores = []

with open("leaderboard.txt", "r") as file:
    for line in file:
        leaderboard_scores.append(int(line.strip()))
        leaderboard_scores.sort(reverse=True)
        leaderboard_scores = leaderboard_scores[:10]

def game_over() :
    global game_state, game_over_time, leaderboard_scores, score
    game_state = "game_over"
    game_over_time = pygame.time.get_ticks()
    leaderboard_scores.append(score)
    leaderboard_scores.sort(reverse=True)
    leaderboard_scores = leaderboard_scores[:10]
    with open("leaderboard.txt", "a") as file:
        file.write(f"{score}\n")

def create_pipe():
    y = random.randint(200, 400)

    top = pygame.Rect(WIDTH, y - pipe_gap - 400, 60, 400)
    bottom = pygame.Rect(WIDTH, y, 60, 400)

    return top, bottom

def reset_game():
    global bird_y, bird_velocity, pipes, score, game_over_time, bird_started
    bird_started = False
    bird_y = HEIGHT // 2
    bird_velocity = 0
    pipes = []
    pipes.extend(create_pipe())
    score = 0
    game_over_time = 0

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if game_state == "menu":
            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()
                if play_button.collidepoint(mx, my):
                    reset_game()
                    game_state = "playing"
                elif leaderboard_button.collidepoint(mx, my):
                    game_state = "leaderboard"
                    ignore_next_click = True
                elif quit_button.collidepoint(mx, my):
                    pygame.quit()
                    sys.exit()

        elif game_state == "leaderboard":
            if event.type == pygame.MOUSEBUTTONDOWN:
                game_state = "menu"

        elif game_state == "playing":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    bird_started = True
                    bird_velocity = -8

        elif game_state == "game_over":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if pygame.time.get_ticks() - game_over_time > 500:
                        reset_game()
                        game_state = "playing"

            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()
                if menu_button.collidepoint(mx, my):
                    game_state = "menu"

    if game_state == "playing":
        if bird_started:
            bird_velocity += gravity
            bird_y += bird_velocity

            for p in pipes:
                p.x -= pipe_speed

            if pipes[-1].x < 200:
                pipes.extend(create_pipe())

            if pipes[0].x < -60:
                pipes = pipes[2:]
                score += 1

        bird_rect = pygame.Rect(50, bird_y, 34, 24)
        for p in pipes:
            if bird_rect.colliderect(p):
                if game_state == "playing":
                    game_over()
                    
        if bird_y <= 0 or bird_y >= HEIGHT - 24:
            if game_state == "playing":
                game_over()

    screen.fill((135, 206, 235))

    if game_state == "menu":
        screen.fill((0, 0, 0))
        pygame.draw.rect(screen, (0, 200, 0), play_button)
        pygame.draw.rect(screen, (0, 200, 0), leaderboard_button)
        pygame.draw.rect(screen, (0, 200, 0), quit_button)

        screen.blit(font.render("Play", True, (255, 255, 255)), (play_button.x+20, play_button.y+10))
        screen.blit(font.render("Leaderboard", True, (255, 255, 255)), (leaderboard_button.x+5, leaderboard_button.y+10))
        screen.blit(font.render("Quit", True, (255, 255, 255)), (quit_button.x+25, quit_button.y+10))

    elif game_state == "leaderboard":
        screen.fill((0, 0, 50))
        screen.blit(font.render("Leaderboard", True, (255, 255, 255)), (100, 30))
        for i, s in enumerate(leaderboard_scores):
            screen.blit(font.render(f"{i+1}. {s}", True, (255, 255, 255)), (150, 60 + i*40))
        screen.blit(font.render("Click anywhere to return", True, (255, 255, 255)), (50, 500))

    elif game_state == "playing":
        screen.fill((135, 206, 235))
        screen.blit(bird_img, (bird_rect.x, bird_rect.y))
        for i, p in enumerate(pipes):
            if i % 2 == 0:  
                screen.blit(pipe_img_top, (p.x, p.y))
            else:           
                screen.blit(pipe_img, (p.x, p.y))
        screen.blit(font.render(f"Score: {score}", True, (255, 255, 255)), (10, 10))

    elif game_state == "game_over":
        screen.fill((0, 0, 0))
        screen.blit(font.render("Game Over!", True, (255, 255, 255)), (120, HEIGHT//2 - 60))
        screen.blit(font.render(f"Final score: {score}", True, (255, 255, 255)), (120, HEIGHT//2 - 10))
        screen.blit(font.render("Press SPACE to restart", True, (255, 255, 255)), (60, HEIGHT//2 + 40))

        pygame.draw.rect(screen, (0, 200, 0), menu_button)
        screen.blit(font.render("Menu", True, (255, 255, 255)), (menu_button.x + 20, menu_button.y + 10))

    pygame.display.flip()
    clock.tick(60)