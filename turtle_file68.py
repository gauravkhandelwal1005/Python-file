import turtle
import colorsys

t = turtle.Turtle()
s = turtle.Screen()
s.bgcolor("black")
t.speed(0)
turtle.tracer(2, 0)

h = 0
n = 110
for i in range(360):
    c = colorsys.hsv_to_rgb(h, 0.95, 1)
    h += 1 / n
    t.color(c)
    t.circle(i, 45)
    t.right(120)
    t.circle(i, 45)
    t.left(242)
    t.width(i / 180 + 1)
turtle.done()
