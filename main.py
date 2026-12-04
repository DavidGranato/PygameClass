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

treats = 0

levels = [0,0,0,0]
multiply = 1


lvl_1_cost = [10,20,30,40]
lvl_2_cost = [1000,2000,4000,8000]
lvl_3_cost = [16000,32000,64000,128000]
lvl_4_cost = [256000,500000,1000000,10000000]

def dog_click(treats):
    print("Click")
    treats = treats + multiply
    return treats
def food_upgrade(treats, multiply):
    print("food")
    
    if treats >= lvl_1_cost[levels[0]]:
        treats = treats - lvl_1_cost[levels[0]]
        
        if levels[0]+1 < len(lvl_1_cost):
            levels[0] += 1
        

        multiply = int(multiply + 5)
        

    return treats, multiply
def water_upgrade(treats, multiply):
    print("water")
    if treats >= lvl_2_cost[levels[1]]:
        treats = treats - lvl_2_cost[levels[1]]
            
        if levels[1]+1 < len(lvl_2_cost):
            levels[1] += 1
        multiply = int(multiply + 35)
            
    
    return treats, multiply

def strength_upgrade(treats, multiply):
    print("strength")
    if treats >= lvl_3_cost[levels[2]]:
        treats = treats - lvl_3_cost[levels[2]]
            
        if levels[2]+1 < len(lvl_3_cost):
            levels[2] += 1
        multiply = int(multiply + 100)
            
    
    return treats, multiply

def bones_upgrade(treats, multiply):
    print("bones")
    if treats >= lvl_4_cost[levels[3]]:
        treats = treats - lvl_4_cost[levels[3]]
            
        if levels[3]+1 < len(lvl_4_cost):
            levels[3] += 1
        multiply = int(multiply + 500)
            
    
    return treats, multiply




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
                treats, multiply = food_upgrade(treats, multiply)
        if event.type == pygame.MOUSEBUTTONDOWN:
            if water_rect.collidepoint(event.pos):
                treats, multiply = water_upgrade(treats, multiply)
        if event.type == pygame.MOUSEBUTTONDOWN:
            if strength_rect.collidepoint(event.pos):
                treats, multiply = strength_upgrade(treats, multiply)
        if event.type == pygame.MOUSEBUTTONDOWN:
            if bones_rect.collidepoint(event.pos):
                treats, multiply = bones_upgrade(treats, multiply)


    # --- Draw everything to the screen ---
    # Always fill the background first, otherwise old frames stay visible.
    screen.fill((26, 26, 26))             # White. Colors are (Red, Green, Blue).

    # Tell PyGame to actually show everything we just drew this frame.
    screen.blit(dog, dog_rect)

    text = font.render(f"Treat!: {treats}", True, font_color)
    screen.blit(text, (300, 10))

    if treats >= lvl_1_cost[levels[0]] and levels[0]+1 != len(lvl_1_cost):
        pygame.draw.rect(screen, button_color, food_rect, border_radius=10)
        text = font.render(f"Food Upgrade: Level {levels[0]}", True, font_color)
        screen.blit(text, (food_rect.x + 5, food_rect.y+5))

    if treats >= lvl_2_cost[levels[1]] and levels[1]+1 != len(lvl_2_cost):
        pygame.draw.rect(screen, button_color, water_rect, border_radius=10)
        text = font.render(f"Water Upgrade: Level {levels[1]}", True, font_color)
        screen.blit(text, (water_rect.x + 5, water_rect.y+5))

    if treats >= lvl_3_cost[levels[2]] and levels[2]+1 != len(lvl_3_cost):
        pygame.draw.rect(screen, button_color, strength_rect, border_radius=10)
        text = font.render(f"Strength Upgrade: Level {levels[2]}", True, font_color)
        screen.blit(text, (strength_rect.x + 5, strength_rect.y+5))

    if treats >= lvl_4_cost[levels[3]] and levels[3]+1 != len(lvl_4_cost):
        pygame.draw.rect(screen, button_color, bones_rect, border_radius=10)
        text = font.render(f"Bones Upgrade: Level {levels[3]}", True, font_color)
        screen.blit(text, (bones_rect.x + 5, bones_rect.y+5))

    pygame.display.flip()

    # Wait so the loop runs at most 60 frames per second.
    # Without this, the game runs as fast as your computer allows.
    clock.tick(60)

# When the loop ends, shut PyGame down cleanly.
pygame.quit()

# ----- end of Step 1 -----
