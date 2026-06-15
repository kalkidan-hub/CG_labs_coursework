import turtle
import math

def draw_arc(center_x, center_y, radius, start_angle, sweep):
    """
    Python implementation of the arc drawing logic.
    n: number of intermediate segments in the arc.
    """
    n = 30  # Number of segments to approximate the curve
    
    # Convert start angle to radians
    angle = math.radians(start_angle)
    
    # Calculate the angle increment for each segment in radians
    angle_inc = math.radians(sweep) / n
    
    # Move the turtle to the starting point of the arc without drawing
    turtle.penup()
    start_x = center_x + radius * math.cos(angle)
    start_y = center_y + radius * math.sin(angle)
    turtle.goto(start_x, start_y)
    turtle.pendown()
    
    # Draw the segments
    for k in range(1, n + 1):
        angle += angle_inc
        next_x = center_x + radius * math.cos(angle)
        next_y = center_y + radius * math.sin(angle)
        turtle.goto(next_x, next_y)

# --- Test the function ---
turtle.speed(0)  # Fastest drawing speed

# Example: Draw a semi-circle (180 degree sweep) starting from 0 degrees
draw_arc(0, 0, 100, 0, 60)

# Keep the window open
turtle.done()