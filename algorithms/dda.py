# DDA Line Drawing Algorithm
# This function draws a line between two points using the DDA method

def draw_line_dda(screen, x1, y1, x2, y2, color):

    # Calculate difference in x and y
    dx = x2 - x1
    dy = y2 - y1

    # Number of steps needed to draw the line
    # We take the maximum because that ensures smooth plotting
    steps = max(abs(dx), abs(dy))

    # Calculate increment values for each step
    x_increment = dx / steps
    y_increment = dy / steps

    # Starting position
    x = x1
    y = y1

    # Loop through each step and plot pixels
    for i in range(steps):

        # Draw pixel at current position
        # set_at() colors a single pixel
        screen.set_at((round(x), round(y)), color)

        # Move to next position
        x += x_increment
        y += y_increment