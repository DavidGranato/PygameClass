# Pioneer Clicker, Step 1: A Window and a Game Loop
# This is Step 1. Steps 2 to 5 are on the Canvas page.

import os
import pygame

# === SETUP ===
# Make Python look for files (images, sounds, music) in the SAME folder as this .py file.
# Without this line, you can get "FileNotFoundError: No file 'pete.png' found"
# when VS Code runs your game from a different folder.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

pygame.init()                                  # Start PyGame so we can use it
screen = pygame.display.set_mode((600, 700))   # Create a 600 by 700 pixel window
pygame.display.set_caption("Pioneer Clicker")  # Text shown in the window's title bar
clock = pygame.time.Clock()                    # Controls how fast the loop runs



dog = pygame.image.load("dog.png").convert_alpha()
dog = pygame.transform.scale(dog, (100, 100))
dog_rect = dog.get_rect()
dog_rect.topleft = (400, 300)

food_rect = pygame.Rect(20,100,280, 50)
water_rect = pygame.Rect(20,225,280, 50)
strength_rect = pygame.Rect(20,350,280, 50)
bones_rect = pygame.Rect(20,475,280, 50)


font = pygame.font.SysFont("Arial", 30)


button_color = (20,20,20)
font_color = (200,200,200)
global treats
treats = 0

levels = [0,0,0,0]
multiply = 1



def dog_click(treats):
    print("Click")
    treats = treats + multiply
    return treats
def food_upgrade(treats):
    print("food")
    if levels[0] == 0:
        if treats >= 100:
            treats -= 100
            levels[0] += 1

def water_upgrade(treats):
    print("water")


def strength_upgrade(treats):
    print("strength")


def bones_upgrade(treats):
    print("bones")





# === MAIN GAME LOOP ===
# This loop runs over and over until the player closes the window.
# Each pass through the loop is called a "frame".
running = True
while running:
    mouse_x, mouse_y = pygame.mouse.get_pos()
    # --- Handle events (clicks, keys, closing the window) ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False                  # Player clicked the X to close the window
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                
                x, y = event.pos
                if x < 500 and x > 400:
                    if y < 400 and y > 300:
                        treats = dog_click(treats)

        if event.type == pygame.MOUSEBUTTONDOWN:
            if food_rect.collidepoint(event.pos):
                food_upgrade(treats)
        if event.type == pygame.MOUSEBUTTONDOWN:
            if water_rect.collidepoint(event.pos):
                water_upgrade(treats)
        if event.type == pygame.MOUSEBUTTONDOWN:
            if strength_rect.collidepoint(event.pos):
                strength_upgrade(treats)
        if event.type == pygame.MOUSEBUTTONDOWN:
            if bones_rect.collidepoint(event.pos):
                bones_upgrade(treats)


    # --- Draw everything to the screen ---
    # Always fill the background first, otherwise old frames stay visible.
    screen.fill((26, 26, 26))             # White. Colors are (Red, Green, Blue).

    # Tell PyGame to actually show everything we just drew this frame.
    screen.blit(dog, dog_rect)

    text = font.render(f"Treat!: {treats}", True, font_color)
    screen.blit(text, (300, 10))

    
    pygame.draw.rect(screen, button_color, food_rect, border_radius=10)
    text = font.render(f"Food Upgrade: Level {levels[0]}", True, font_color)
    screen.blit(text, (food_rect.x + 5, food_rect.y+5))

    pygame.draw.rect(screen, button_color, water_rect, border_radius=10)
    text = font.render(f"Food Upgrade: Level {levels[1]}", True, font_color)
    screen.blit(text, (water_rect.x + 5, water_rect.y+5))
    
    pygame.draw.rect(screen, button_color, strength_rect, border_radius=10)
    text = font.render(f"Food Upgrade: Level {levels[2]}", True, font_color)
    screen.blit(text, (strength_rect.x + 5, strength_rect.y+5))
    
    pygame.draw.rect(screen, button_color, bones_rect, border_radius=10)
    text = font.render(f"Food Upgrade: Level {levels[3]}", True, font_color)
    screen.blit(text, (bones_rect.x + 5, bones_rect.y+5))

    pygame.display.flip()

    # Wait so the loop runs at most 60 frames per second.
    # Without this, the game runs as fast as your computer allows.
    clock.tick(60)

# When the loop ends, shut PyGame down cleanly.
pygame.quit()

# ----- end of Step 1 -----
