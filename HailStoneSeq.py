import pygame
# import math
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *


def draw_hailstone_sequence(n):
    sequence = []
    while n != 1:
        sequence.append(n)
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
    sequence.append(1)  # Append the last element, which is 1

    glBegin(GL_LINE_STRIP)
    for i, value in enumerate(sequence):
        glVertex2f(i, value)
    glEnd()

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


    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        draw_hailstone_sequence(1000000)  # Example: Draw the Hailstone sequence for n=27
        pygame.display.flip()     
        clock.tick(60)
    
    pygame.quit()

if __name__ == "__main__":
    main()