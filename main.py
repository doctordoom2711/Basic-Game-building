

import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
PURPLE = (128, 0, 128)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My Game Screen")

title_font = pygame.font.Font(None, 64)
subtitle_font = pygame.font.Font(None, 36)
text_font = pygame.font.Font(None, 28)

clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    screen.fill(WHITE)
    
    pygame.draw.rect(screen, RED, (50, 100, 150, 100))
    pygame.draw.rect(screen, GREEN, (600, 100, 150, 100))
    pygame.draw.rect(screen, BLACK, (600, 100, 150, 100), 3)
    pygame.draw.rect(screen, BLUE, (50, 400, 200, 80))
    pygame.draw.rect(screen, YELLOW, (325, 300, 150, 120))
    pygame.draw.rect(screen, PURPLE, (550, 400, 200, 80), border_radius=15)
    
    title_text = title_font.render("GAME SCREEN", True, BLACK)
    title_rect = title_text.get_rect(center=(WIDTH // 2, 40))
    screen.blit(title_text, title_rect)
    
    subtitle_text = subtitle_font.render("Welcome to Pygame!", True, BLUE)
    subtitle_rect = subtitle_text.get_rect(center=(WIDTH // 2, 250))
    screen.blit(subtitle_text, subtitle_rect)
    
    label1 = text_font.render("Red Box", True, WHITE)
    screen.blit(label1, (70, 135))
    
    label2 = text_font.render("Green Box", True, BLACK)
    screen.blit(label2, (615, 135))
    
    label3 = text_font.render("Player Status", True, WHITE)
    screen.blit(label3, (65, 425))
    
    instructions = text_font.render("Press X to close window", True, BLACK)
    screen.blit(instructions, (250, 550))
    
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
