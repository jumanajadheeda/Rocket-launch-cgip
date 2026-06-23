# Midpoint Circle Drawing Algorithm
# This function draws a circle using integer calculations

def draw_circle_midpoint(screen, xc, yc, radius, color):

    # Starting point at the top of the circle
    x = 0
    y = radius

    # Decision parameter
    p = 1 - radius

    # Function to draw all 8 symmetric points
    def plot_circle_points(xc, yc, x, y):
        screen.set_at((xc + x, yc + y), color)
        screen.set_at((xc - x, yc + y), color)
        screen.set_at((xc + x, yc - y), color)
        screen.set_at((xc - x, yc - y), color)
        screen.set_at((xc + y, yc + x), color)
        screen.set_at((xc - y, yc + x), color)
        screen.set_at((xc + y, yc - x), color)
        screen.set_at((xc - y, yc - x), color)

    # Draw initial points
    plot_circle_points(xc, yc, x, y)

    while x < y:
        x += 1

        # Update decision parameter
        if p < 0:
            p += 2 * x + 1
        else:
            y -= 1
            p += 2 * (x - y) + 1

        # Plot symmetric points
        plot_circle_points(xc, yc, x, y)