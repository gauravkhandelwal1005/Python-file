import turtle as t
from math import sin, cos, pi
t.bgcolor("#0c0f20")
t.speed(0)
t.pensize(2)
colors = ["cyan", "magenta",
          "violet", "gold"]
for i in range(24):
    a = i * pi / 12
    r = 80
    x = r * cos(a)
    y = r * sin(a)
    t.penup()
    t.goto(x, y)
    t.setheading(i * 15)
    t.pencolor(colors[i % 4])
    t.pendown()
    for _ in range(6):
        t.forward(72)
        t.left(60)
t.done()
    
