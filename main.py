# Import the pygame library
# Pygame allows us to create graphics windows and draw pixels
import pygame

from algorithms.dda import draw_line_dda
from algorithms.bresenham import draw_line_bresenham
from algorithms.midpoint_circle import draw_circle_midpoint
from objects.rocket import draw_rocket, draw_launch_pad

# Import sys to allow proper program exit
import sys
import random

# Initialize pygame
# This prepares the graphics system
pygame.init()


# Window size (width and height)
WIDTH = 800
HEIGHT = 600


# Create the display window
# This is the screen where everything will be drawn
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)


# Set title of the window
pygame.display.set_caption("2D Rocket Launch Simulation - Computer Graphics Project")

# Create a clock object
# This controls how fast the program runs
clock = pygame.time.Clock()

# Create random stars
stars = []
# Camera scroll value (how much the world has moved)
camera_offset = 0

for i in range(100):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    # each star gets a different speed
    speed = random.randint(1, 4)

    stars.append([x, y, speed])

# Initial rocket position
rocket_x = WIDTH // 2 - 30
rocket_y = 450

# Rocket launch state
launched = False

# Main program loop
running = True

while running:
    # Check for events (like closing the window)
    for event in pygame.event.get():
        # If user clicks the close button
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                launched = True
        #to  allow window resizing and adjust the screen accordingly
        if event.type == pygame.VIDEORESIZE:
            WIDTH, HEIGHT = event.w, event.h
            screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
    # Fill the screen with dark blue color
    # This will represent space background
    screen.fill((10, 10, 40))
    
    if not launched:
        font = pygame.font.SysFont(None, 36)
        text = font.render("Press SPACE to Launch", True, (255,255,255))
        text_rect = text.get_rect(center=(WIDTH//2, 50))
        screen.blit(text, text_rect)

    # Rocket movement speed
    rocket_speed = 1
    scroll_speed = 2

    if launched:
    # Move rocket upward until it reaches the middle of screen
        if rocket_y > HEIGHT // 2:
            rocket_y -= rocket_speed

    # After reaching middle, move the camera instead
        else:
            camera_offset += rocket_speed

    for star in stars:
        # draw star-and int prevents drawing glitches.
        screen.set_at((int(star[0]), int(star[1])), (255, 255, 255))
        # move star with its own speed-[x_position(start[0]), y_position(star[1]), (start[2])speed]
        if launched:
            star[1] += star[2] * scroll_speed

    # Reset star when it goes off screen-reappar on top with new random x position
        if star[1] > HEIGHT:
            star[1] = 0
            star[0] = random.randint(0, WIDTH)

    # Launch pad world position (on the ground)
    launch_pad_world_y = HEIGHT - 80

    # Calculate where launch pad appears on screen
    launch_pad_screen_y = launch_pad_world_y + camera_offset

    # Draw launch pad only if still visible
    if launch_pad_screen_y < HEIGHT:
        draw_launch_pad(screen, int(rocket_x), int(launch_pad_screen_y))

    rocket_x = WIDTH // 2 - 30
    # Draw the rocket
    draw_rocket(screen, int(rocket_x), int(rocket_y))

    # Update the screen
    pygame.display.update()

    # Limit the loop to 60 frames per second
    clock.tick(60)


# Properly close pygame
pygame.quit()

# Exit the program
sys.exit()