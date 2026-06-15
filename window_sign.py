import pygame
import math
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *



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

    brush_size = 8.0
    strokes = []
    current_stroke = None
    drawing = False

    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                x, y = event.pos
                current_stroke = [(x, display[1] - y)]
                strokes.append(current_stroke)
                drawing = True
            elif event.type == pygame.MOUSEMOTION and drawing and event.buttons[0]:
                x, y = event.pos
                current_stroke.append((x, display[1] - y))
            elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                drawing = False
                current_stroke = None
        
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glColor3f(0.0, 0.0, 0.0)
        glLineWidth(brush_size)
        glPointSize(brush_size)

        for stroke in strokes:
            if len(stroke) >= 2:
                glBegin(GL_LINE_STRIP)
                for x, y in stroke:
                    glVertex2f(x, y)
                glEnd()

        
       
        pygame.display.flip()     
        clock.tick(60)
    
    pygame.quit()

if __name__ == "__main__":
    main()