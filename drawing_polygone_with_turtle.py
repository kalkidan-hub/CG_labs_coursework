import turtle
import math

def ngon(n, cx, cy, radius, rot_angle):
    # If the number of sides is less than 3, it's not a polygon
    if n < 3:
        return

    # Convert initial rotation angle from degrees to radians
    angle = rot_angle * math.pi / 180
    
    # Calculate the angle increment (2*pi / n)
    angle_inc = 2 * math.pi / n
    
    # Create the turtle object
    t = turtle.Turtle()
    t.penup()
    
    # Move to the first vertex: radius * cos(angle) + cx, radius * sin(angle) + cy
    start_x = radius * math.cos(angle) + cx
    start_y = radius * math.sin(angle) + cy
    t.goto(start_x, start_y)
    
    t.pendown()
    
    # Repeat n times to draw each side
    n //= 4
    for i in range(n):
        angle += angle_inc  # Increment the angle for the next vertex
        next_x = radius * math.cos(angle) + cx
        next_y = radius * math.sin(angle) + cy
        t.goto(next_x, next_y)


# Example usage: Draw a heptagon centered at (0,0)
ngon(50, 0, 0, 200, 30)
turtle.done()