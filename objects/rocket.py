# Import our algorithms
from algorithms.dda import draw_line_dda
from algorithms.bresenham import draw_line_bresenham
from algorithms.midpoint_circle import draw_circle_midpoint


# Function to draw the rocket
def draw_rocket(screen, x, y):

    # ---------------------------
    # Rocket Body (Rectangle)
    # ---------------------------

    draw_line_bresenham(screen, x, y, x, y - 120, (255, 255, 255))        # left side
    draw_line_bresenham(screen, x + 60, y, x + 60, y - 120, (255, 255, 255))  # right side
    draw_line_bresenham(screen, x, y, x + 60, y, (255, 255, 255))         # bottom
    draw_line_bresenham(screen, x, y - 120, x + 60, y - 120, (255, 255, 255)) # top

    # ---------------------------
    # Nose Cone (Triangle)
    # ---------------------------

    draw_line_dda(screen, x, y - 120, x + 30, y - 170, (255, 255, 255))
    draw_line_dda(screen, x + 60, y - 120, x + 30, y - 170, (255, 255, 255))

    # ---------------------------
    # Left Fin
    # ---------------------------

    draw_line_dda(screen, x, y, x - 30, y + 40, (255, 255, 255))
    draw_line_dda(screen, x - 30, y + 40, x, y + 20, (255, 255, 255))

    # ---------------------------
    # Right Fin
    # ---------------------------

    draw_line_dda(screen, x + 60, y, x + 90, y + 40, (255, 255, 255))
    draw_line_dda(screen, x + 90, y + 40, x + 60, y + 20, (255, 255, 255))

    # ---------------------------
    # Rocket Window
    # ---------------------------

    draw_circle_midpoint(screen, x + 30, y - 60, 12, (0, 255, 255))


# Draw the launch pad under the rocket
def draw_launch_pad(screen, x, y):

    # Ground line
    draw_line_bresenham(screen, x - 200, y + 40, x + 260, y + 40, (200, 200, 200))

    # Platform base
    draw_line_bresenham(screen, x - 40, y + 10, x + 100, y + 10, (255, 255, 255))

    # Left support stand
    draw_line_dda(screen, x - 40, y + 10, x - 40, y + 40, (255, 255, 255))

    # Right support stand
    draw_line_dda(screen, x + 100, y + 10, x + 100, y + 40, (255, 255, 255))

    # Platform bottom
    draw_line_bresenham(screen, x - 40, y + 40, x + 100, y + 40, (255, 255, 255))