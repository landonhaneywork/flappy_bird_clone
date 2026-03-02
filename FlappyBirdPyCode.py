# Import the necessary Libraries
from tracemalloc import start
import pygame
import os
import random

pygame.init()

current_folder = os.path.dirname(os.path.abspath(__file__))

# Load assets from the "assets" folder for the exe file
backgroundImg = pygame.image.load(os.path.join(current_folder, "assets", "flappybirdbg copy.png"))
image = pygame.image.load(os.path.join(current_folder, "assets", "flappybird copy.png"))
top_pipe_img = pygame.image.load(os.path.join(current_folder, "assets", "toppipe copy.png"))
bottom_pipe_img = pygame.image.load(os.path.join(current_folder, "assets", "bottompipe copy.png"))

# Screen setup
screen_width = 450
screen_height = 700
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Flappy Bird Game")

# Load the assets
# backgroundImg = pygame.image.load("assets/flappybirdbg copy.png")
backgroundImg = pygame.transform.scale(backgroundImg, (screen_width, screen_height))
# image = pygame.image.load("assets/flappybird copy.png")
scaledImg = pygame.transform.scale(image, (image.get_width() // 10, image.get_height() // 10))
bird_rect = scaledImg.get_rect(center=(screen_width // 4, screen_height // 2))
# top_pipe_img = pygame.image.load("assets/toppipe copy.png")
top_pipe_img = pygame.transform.scale(top_pipe_img, (top_pipe_img.get_width() // 6, top_pipe_img.get_height() // 6))
# bottom_pipe_img = pygame.image.load("assets/bottompipe copy.png")
bottom_pipe_img = pygame.transform.scale(bottom_pipe_img, (bottom_pipe_img.get_width() // 6, bottom_pipe_img.get_height() // 6))

# Font for score and game-over text
font = pygame.font.Font(None, 40)
large = pygame.font.Font(None, 80)

# Game variables
gravity = 0.8
bird_movement = 0
jump_force = -12
pipe_gap = 156
pipe_speed = 5
pipe_frequency = 1100
pipe_list = []
high_score = 0

SPAWNPIPE = pygame.USEREVENT
pygame.time.set_timer(SPAWNPIPE, pipe_frequency)

game_active = False
score = 0

# Creates the pipes to scale
def create_pipe():
    pipe_height = random.randint(screen_height // 5, 500)
    top_pipe_rect = top_pipe_img.get_rect(midbottom=(screen_width + 50, pipe_height - pipe_gap // 2))
    bottom_pipe_rect = bottom_pipe_img.get_rect(midtop=(screen_width + 50, pipe_height + pipe_gap // 2))
    return top_pipe_rect, bottom_pipe_rect

# Checks if the game is over (if the bird is out of bounds or collids with a pipe)
def check_game_over():
    if bird_rect.top <= 0 or bird_rect.bottom >= screen_height:
        return True
    for top_pipe, bottom_pipe in pipe_list:
        if bird_rect.colliderect(top_pipe) or bird_rect.colliderect(bottom_pipe):
            return True
    return False

# Resets the game to its original state (resets bird position, clears the array of pipes, resets the score to 0)
def reset_game():
    global bird_rect, bird_movement, pipe_list, score, scored_pipes
    bird_rect.center = (screen_width // 4, screen_height // 2)
    bird_movement = 0
    pipe_list = []
    score = 0
    scored_pipes = []

# Adds one to the score for every pipe that has been passed
def update_score():
    scored_pipes = []
    global score
    for top_pipe, bottom_pipe in pipe_list:
        
        # Check if the bird has passed the pipes and they haven't been scored
        if bird_rect.left > top_pipe.right:
            scored_pipes.append(1)  # Mark the pipe as scored
        score = len(scored_pipes)

        

# Displays the score in the top left of the screen
def display_score():
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

# Main game loop  
running = True
while running:
    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        # Checks for a spacebar click and if it is true, the bird will jump
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if game_active:
                    bird_movement = jump_force
                else:
                    game_active = True
                    reset_game()
        if event.type == SPAWNPIPE and game_active:
            pipe_list.append(create_pipe())
    # As soon as the game starts, gravity will begin to affect the bird
    if game_active:
        bird_movement += gravity
        bird_rect.y += bird_movement

        if check_game_over():
            game_active = False

        # Move pipes to the left
        pipe_list = [(top.move(-pipe_speed, 0), bottom.move(-pipe_speed, 0)) for top, bottom in pipe_list]

        if score > high_score:
            high_score = score
        # Displays the updated score
        update_score()

        # Display background and elements
        screen.blit(backgroundImg, (0, 0))
        screen.blit(scaledImg, bird_rect)
        for top_pipe, bottom_pipe in pipe_list:
            screen.blit(top_pipe_img, top_pipe)
            screen.blit(bottom_pipe_img, bottom_pipe)

        display_score()

    else:
        # Display game-over screen
        screen.blit(backgroundImg, (0, 0))
        game_over_text = font.render(f"High Score: {high_score}", True, (255, 255, 255))
        restart_text = font.render("Press SPACE to Restart", True, (255, 255, 255))
        score_text = large.render(f"{score}", True, (255, 255, 255))
        screen.blit(game_over_text, (screen_width // 2 - game_over_text.get_width() // 2, screen_height // 2 - 50))
        screen.blit(restart_text, (screen_width // 2 - restart_text.get_width() // 2, screen_height // 2 + 10))
        screen.blit(score_text, (screen_width // 2 - score_text.get_width() // 2, screen_height // 2 - 200))

    # Update the display
    pygame.display.flip()

    pygame.time.Clock().tick(95)

