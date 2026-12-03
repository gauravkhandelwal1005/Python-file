import math
import turtle

t = turtle.Turtle()
s = turtle.Screen()
s.bgcolor("black")
t.speed(0)
t.width(1.5)
colors = ["spring green", "cyan", "lime", "aqua"]

n, d = 6, 71
for i in range(361):
    t.color(colors[i % len(colors)])
    k = math.radians(i * d)
    r = 165 * math.sin(n * k)
    x = r * math.cos(k)
    y = r * math.sin(k)
    if i == 0:
        t.penup()
        t.goto(x, y)
        t.pendown()
    else:
        t.goto(x, y)
        
        
