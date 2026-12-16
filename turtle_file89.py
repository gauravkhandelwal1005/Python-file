import turtle as t
from math import sin, cos, radians
t.bgcolor("#0c1020")
t.speed(0)
t.pensize(2)
colors = ["cyan", "violet",
          "magenta", "gold"]
for i in range(32):
    r = 160 * 0.92 ** i
    a = radians(i * 9)
    t.penup()
    t.goto(r * cos(a), r * sin(a))
    t.pencolor(colors[i % 4])
    t.pendown()
    for j in range(1, 5):
        b = a + j * 1.5707963
        x = r * cos(b)
        y = r * sin(b)
        t.goto(x, y)
t.done()
