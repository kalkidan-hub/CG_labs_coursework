import turtle

screen = turtle.Screen()
# screen.title("Turtle Graphics")
# screen.bgcolor("white")

pen = turtle.Turtle()
pen.shape("turtle")
pen.pensize(3)
pen.color("blue")

# pen.forward(100)
# pen.right(45)
# pen.forward(100)
# pen.right(45)
# pen.forward(80)

pen.backward(100)
pen.penup()
pen.goto(50, 50)
pen.pendown()
pen.forward(100)

turtle.done()