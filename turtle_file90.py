import turtle as t
from math import sin, cos, pi
t.bgcolor("#0c0f20")
t.speed(0)
t.pensize(2)
R = 140
sides = [3, 4, 5, 6, 8, 12,
         24, 48, 96, 100]
for n in sides:
    t.clear()
    t.pencolor()
    for i in range(1 + n):
        a = 2 * pi * i / n
        x = R * cos(a)
        y = R * sin(a)
        if i == 0:
            t.penup()
        t.goto(x, y)
        t.pendown()
    t.getscreen().update()
t.done()
