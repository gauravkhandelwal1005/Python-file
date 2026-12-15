import math 
import turtle
t = turtle.Turtle()
t.speed(0)
R, r = 110, 46
def star(n, cx, cy):
    t.penup()
    for i in range(2 * n + 1):
        rad = R if i % 2 == 0 else r
        a = math.radians(90 + i * 180 / n)
        x = cx + rad * math.cos(a)
        y = cy + rad * math.sin(a)
        t.goto(x, y)
        t.pendown()
for n in range(5, 9):
    cx = 130 if n % 2 == 0 else -130
    cy = 110 if n < 7 else -110
    star(n, cx, cy)
turtle.done()
