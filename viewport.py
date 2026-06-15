import pygame
import math
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

# sin function without mapping, 
def draw_sin_function():
    # Draw the sine function from -2pi to 2pi
    glBegin(GL_LINE_STRIP)
    for i in range(-360, 361):
        angle = math.radians(i)
        y = math.sin(angle)
        glVertex2f(angle, y)
    glEnd()
# sin function with mapping,
def draw_sin_function_mapped(x):
    # Draw the sine function from -2pi to 2pi, mapped to the viewport
    glBegin(GL_LINE_STRIP)
    for i in range(-360, 361):
        angle = math.radians(i)
        y = math.sin(angle)
        # Map angle from [-2pi, 2pi] to [-1, 1]
        mapped_x = angle / (2 * math.pi)
        glVertex2f(mapped_x, y)
    glEnd()

# flipping the image,

# elongate and shorten the image,

# clipping 




def main():
    pygame.init()
    display = (640, 480)
    screen = pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
    pygame.display.set_caption("PyOpenGL Window")
    
    # Set up OpenGL projection
    glClearColor(1.0, 1.0, 1.0, 0.0)

    #set up viewport
    
    glViewport(0, 0, display[0], display[1])


    clock = pygame.time.Clock()
    running = True
    
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        draw_sin_function()
        pygame.display.flip()     
        clock.tick(60)
    
    pygame.quit()

if __name__ == "__main__":
    main()