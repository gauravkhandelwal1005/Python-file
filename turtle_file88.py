import turtle as t
from math import sqrt
t.bgcolor("#0d1220")
t.speed(0)
t.hideturtle()
s = 42
h = s * sqrt(3) / 2
colors = ["cyan", "gold", "magenta",
          "violet", "turquoise"]
for r in range(7):
    for c in range(12):
        x = (c - 6) * s / 2
        y = (3 - r) * h
        t.penup()
        t.goto(x, y)
        t.setheading(60 if c % 2 == 0
                     else 0)
        t.color(colors[(r + c) % 5])
        t.pendown()
        for _ in range(3):
            t.forward(s)
            t.right(120)
t.done()
