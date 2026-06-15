from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

angle = 0.0

def init():
    glClearColor(0.08, 0.08, 0.12, 1.0)
    glEnable(GL_DEPTH_TEST)

def reshape(w, h):
    if h == 0:
        h = 1
    glViewport(0, 0, w, h)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(45.0, w / h, 1.0, 100.0)
    glMatrixMode(GL_MODELVIEW)

def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()

    # Move camera back so cube is visible
    glTranslatef(0.0, 0.0, -6.0)

    # Rotate cube
    glRotatef(angle, 1.0, 1.0, 0.0)

    glColor3f(0.2, 0.8, 1.0)
    glutSolidCube(2.0)   # try glutWireCube(2.0) for wireframe

    glutSwapBuffers()

def idle():
    global angle
    angle = (angle + 0.2) % 360.0
    glutPostRedisplay()

def keyboard(key, x, y):
    if key == b'\x1b' or key == b'q':  # ESC or q
        glutLeaveMainLoop()

def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(800, 600)
    glutCreateWindow(b"GLUT Cube")

    init()
    glutDisplayFunc(display)
    glutReshapeFunc(reshape)
    glutIdleFunc(idle)
    glutKeyboardFunc(keyboard)

    glutMainLoop()

if __name__ == "__main__":
    main()