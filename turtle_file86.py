import turtle as t
from math import sqrt
t.bgcolor("#0d1221")
t.speed(0)
t.pensize(2)
s = 36
for q in range(-2, 3):
    for r in range(-2, 3):
        if abs(q + r) > 2:
            continue
        x = s * 1.5 * q
        y = s * sqrt(3) * (r + q / 2)
        t.penup()
        t.goto(x + s, y)
        t.setheading(120)
        t.pencolor("gold")
        t.pendown()
        for _ in range(6):
            t.forward(s)
            t.left(60)
t.done()
