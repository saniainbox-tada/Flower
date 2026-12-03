import turtle
import random

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("#111111")
screen.title("Python Turtle 6-Petal Lily")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

def draw_petal(center_angle, radius, arc_angle, fill_color, border_color):
    """Draws a pointed lily petal centered exactly along center_angle."""
    t.penup()
    t.goto(0, 0)
    # Offset starting heading so the petal's tip points straight along center_angle
    t.setheading(center_angle - (arc_angle / 2))
    t.pendown()
    
    t.color(border_color, fill_color)
    t.begin_fill()
    t.circle(radius, arc_angle)
    t.left(180 - arc_angle)
    t.circle(radius, arc_angle)
    t.left(180 - arc_angle)
    t.end_fill()

def draw_spots(center_angle):
    """Adds speckles along the exact centerline of a petal."""
    t.penup()
    t.goto(0, 0)
    t.setheading(center_angle)
    t.color("#660022")
    for _ in range(12):
        dist = random.randint(25, 85)
        offset = random.randint(-12, 12)
        t.forward(dist)
        t.right(90)
        t.forward(offset)
        t.dot(random.randint(3, 5))
        t.backward(offset)
        t.left(90)
        t.backward(dist)

# 1. Draw the 3 outer petals at 30°, 150°, and 270°
for i in range(3):
    angle = i * 120 + 30
    draw_petal(angle, 190, 65, "#ff758f", "#c9184a")
    draw_spots(angle)

# 2. Draw the 3 inner petals directly between them at 90°, 210°, and 330°
for i in range(3):
    angle = i * 120 + 90
    draw_petal(angle, 175, 58, "#ffb3c1", "#ff4d6d")
    draw_spots(angle)

# 3. Draw the green/yellow center throat
t.penup()
t.goto(0, -18)
t.setheading(0)
t.color("#aacc00")
t.begin_fill()
t.circle(18)
t.end_fill()

# 4. Draw 6 stamens
for i in range(6):
    t.penup()
    t.goto(0, 0)
    t.setheading(i * 60 + 15)
    t.pendown()
    t.pensize(2)
    t.color("#d4e09b")
    t.circle(110, 45)
    t.color("#8c3b00")
    t.begin_fill()
    t.circle(5)
    t.end_fill()

turtle.done()
