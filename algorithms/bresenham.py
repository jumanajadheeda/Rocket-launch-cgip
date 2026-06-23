# Bresenham Line Drawing Algorithm
# This algorithm draws a line using only integer calculations

def draw_line_bresenham(screen, x1, y1, x2, y2, color):

    # Calculate the differences
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    # Determine direction of movement
    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1

    # Initial decision parameter
    err = dx - dy

    while True:

        # Plot the current pixel
        screen.set_at((x1, y1), color)

        # Stop when the end point is reached
        if x1 == x2 and y1 == y2:
            break

        e2 = 2 * err

        # Adjust x coordinate
        if e2 > -dy:
            err -= dy
            x1 += sx

        # Adjust y coordinate
        if e2 < dx:
            err += dx
            y1 += sy