import turtle
import math

# Screen setup
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Python Mandala Art")

# Turtle setup
pen = turtle.Turtle()
pen.speed(0)
pen.width(2)
pen.hideturtle()

colors = ["red", "orange", "yellow", "green", "cyan", "blue", "purple"]

# Mandala function
def draw_mandala(radius, petals):
    for i in range(petals):
        pen.color(colors[i % len(colors)])
        pen.circle(radius)
        pen.left(360 / petals)

# Draw layered mandala
for r in range(50, 200, 30):
    draw_mandala(r, 12)

# Keep window open
screen.mainloop()
