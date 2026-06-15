import pygame
import math
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *


PHI = (1 + math.sqrt(5)) / 2


def draw_square(x, y, size):
    glBegin(GL_LINE_LOOP)
    glVertex2f(x, y)
    glVertex2f(x + size, y)
    glVertex2f(x + size, y + size)
    glVertex2f(x, y + size)
    glEnd()


def draw_recursive_cut(x, y, width, height, min_size=8):
    # Directions: 0=left, 1=top, 2=right, 3=bottom
    direction = 2

    while width >= min_size and height >= min_size:
        side = min(width, height)

        if width >= height:
            # Remove a square from the horizontal side of the remaining rectangle.
            if direction == 0:
                sq_x, sq_y = x, y
                x += side
            elif direction == 2:
                sq_x, sq_y = x + width - side, y
            else:
                # Fallback keeps the pattern stable for any unexpected direction.
                sq_x, sq_y = x, y
                x += side

            draw_square(sq_x, sq_y, side)
            width -= side
        else:
            # Remove a square from the vertical side of the remaining rectangle.
            if direction == 1:
                sq_x, sq_y = x, y + height - side
            elif direction == 3:
                sq_x, sq_y = x, y
                y += side
            else:
                # Fallback keeps the pattern stable for any unexpected direction.
                sq_x, sq_y = x, y
                y += side

            draw_square(sq_x, sq_y, side)
            height -= side

        direction = (direction + 1) % 4

def main():
    pygame.init()
    display = (640, 480)
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
    pygame.display.set_caption("PyOpenGL Window")
    
    # Set up OpenGL projection
    glClearColor(1.0, 1.0, 1.0, 0.0)
    glColor3f(0.0, 0.0, 0.0)
    glPointSize(8.0)
    
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0.0, 640.0, 0.0, 480.0)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    # Start from a golden rectangle centered on screen.
    rect_h = 300.0
    rect_w = rect_h * PHI
    start_x = (display[0] - rect_w) / 2
    start_y = (display[1] - rect_h) / 2

    glColor3i(1,0,0)
    glPointSize(12)
    glBegin(GL_POINTS)
    glVertex2f(start_x, start_y)
    glEnd()

    glColor3f(0.0, 0.0,0.0)

    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)


        glLineWidth(4.0)
        draw_recursive_cut(start_x, start_y, rect_w, rect_h)

       
        pygame.display.flip()     
        clock.tick(60)
    
    pygame.quit()

if __name__ == "__main__":
    main()