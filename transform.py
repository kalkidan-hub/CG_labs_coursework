import pygame
from pygame.locals import DOUBLEBUF, OPENGL
from OpenGL.GL import *
from OpenGL.GLU import *
import numpy as np


def draw_triangle():
	glBegin(GL_TRIANGLES)
	glVertex2f(-50.0, -50.0)
	glVertex2f(50.0, -50.0)
	glVertex2f(0.0, 50.0)
	glEnd()

def draw_rectangle():
    glBegin(GL_QUADS)
    glVertex2f(-50.0, -50.0)
    glVertex2f(50.0, -50.0)
    glVertex2f(50.0, 50.0)
    glVertex2f(-50.0, 50.0)
    glEnd()
    
def shear_x(shx, shy):
    return np.array([
        [1.0, shx, 0.0, 0.0],
        [shy, 1.0, 0.0, 0.0],
        [0.0, 0.0, 1.0, 0.0],
        [0.0, 0.0, 0.0, 1.0],
    ], dtype=np.float32)


def main():
    pygame.init()
    screen = pygame.display.set_mode((800, 600), DOUBLEBUF | OPENGL)
    pygame.display.set_caption("Triangle Translation")

    glClearColor(1.0, 1.0, 1.0, 1.0)
    glColor3f(1.0, 0.0, 0.0)

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0.0, 800.0, 0.0, 600.0)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        glClear(GL_COLOR_BUFFER_BIT)
        

        
        glLoadIdentity()
        draw_rectangle()
        glTranslatef(300.0, 200.0, 0.0)
        glMultMatrixf(shear_x(0.4, 0.6).T)
        glScale(3.0, 2.0, 1.0)
        glRotatef(45, 0.0, 0.0, 1.0)
        draw_rectangle()
            

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
	main()
