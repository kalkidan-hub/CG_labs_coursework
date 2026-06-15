import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

# TODO: Write a function to the requested drawing here.

# Draw a dot/dots
def draw_dot(x,y):
    glBegin(GL_POINTS)
    glVertex2f(x,y)
    glVertex2f(x+10,y+10)
    glEnd()

# Draw a line/lines
def draw_line(x1,y1,x2,y2):
    glBegin(GL_LINES)
    glVertex2f(x1,y1)
    glVertex2f(x2,y2)
    glEnd()

# drawing lineloop to connect the last point to the first point
def draw_line_loop():
    glColor3f(0.0, 1.0, 0.0)
    glLineWidth(10.0)
    points = [(100, 100), (200, 200), (300, 100)]
    glBegin(GL_LINE_LOOP)
    glVertex2f(points[0][0], points[0][1])
    glVertex2f(points[1][0], points[1][1])
    glVertex2f(points[2][0], points[2][1])
    glEnd()
# Using LineWidth to change the thickness of the line


# Draw a triangle
# def draw_triangle():
#     glBegin(GL_TRIANGLES)
#     glVertex2f(100, 100)
#     glVertex2f(200, 200)
#     glVertex2f(300, 100)
#     glEnd()

# Draw Polygon
def draw_polygon():
    glBegin(GL_POLYGON)
    glVertex2f(100, 100)
    glVertex2f(200, 200)
    glVertex2f(300, 100)
    glVertex2f(250, 50)
    glVertex2f(150, 50)
    glEnd()



def main():
    pygame.init()
    display = (640, 480)
    screen = pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
    pygame.display.set_caption("PyOpenGL Window")
    
    # Set up OpenGL projection
    glClearColor(1.0, 1.0, 1.0, 0.0)
    glColor3f(1.0, 0.0, 0.0)
    # glPointSize(10.0)
    
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0.0, 640.0, 0.0, 480.0)

    clock = pygame.time.Clock()
    running = True
    
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        
        # call the function here
        # draw_dot(320, 240) 
        # draw_line(100, 100, 540, 380)
        # draw_line_loop()
        # draw_triangle()
        draw_polygon()

        pygame.display.flip()     
        clock.tick(60)
    
    pygame.quit()

if __name__ == "__main__":
    main()