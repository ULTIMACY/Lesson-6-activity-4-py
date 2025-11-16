import turtle

# create turtle and screen
t = turtle.Turtle()
s = turtle.Screen()
s.bgcolor("black")

t.speed("fastest")
t.pensize(2)
t.hideturtle()

# List of colors for shapes
colors = ["red", "green", "blue"]

# Function to draw a regular polygon
def draw_polygon(sides, length, color):
    t.pencolor(color)
    t.pendown()
    for _ in range(sides):
        t.forward(length)
        t.left(360 / sides)
    t.penup()
    t.forward(length * 2)  # move forward to create space for next shape

# Draw an equilateral triangle
draw_polygon(3, 100, colors[0])

# Draw a rectangle (4 sides, different lengths)
t.pencolor(colors[1])
t.pendown()
for side, angle in zip([150, 100, 150, 100], [90, 90, 90, 90]):
    t.forward(side)
    t.left(angle)
t.penup()
t.forward(300)  # move forward to make space for next shape

# Draw a hexagon
draw_polygon(6, 60, colors[2])

# Keep window open
turtle.done()
