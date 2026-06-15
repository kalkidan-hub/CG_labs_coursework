import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

# Constants from the textbook
M = 40
L = 3

def next_point(px, py):
    qx = M * (1 + 2*L) - py + abs(px - L*M)
    qy = px
    return qx, qy

def iterate(start_x, start_y, num_iterations=10000000):
    points = []
    px, py = start_x, start_y
    for _ in range(num_iterations):
        px, py = next_point(px, py)
        points.append((px, py))
    return points

def draw_points(points):
    glBegin(GL_POINTS)
    for (x, y) in points:
        glVertex2f(x, y)
    glEnd()

# Screen size matches textbook suggestion (640x480)
WIDTH, HEIGHT = 640, 480

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT), DOUBLEBUF | OPENGL)
pygame.display.set_caption("Gingerbread Man - Strange Attractor")

# Map pixel coords to attractor coordinate space
glMatrixMode(GL_PROJECTION)
glLoadIdentity()
gluOrtho2D(0, WIDTH, 0, HEIGHT)
glMatrixMode(GL_MODELVIEW)
glLoadIdentity()

glClearColor(0.0, 0.0, 0.0, 1.0)
glPointSize(1.0)
glColor3f(1.0, 0.8, 0.4)  # warm ginger colour

# Draw the default starting point from the textbook
all_points = iterate(115, 121)

running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == QUIT:
            running = False
        

    glClear(GL_COLOR_BUFFER_BIT)
    draw_points(all_points)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()