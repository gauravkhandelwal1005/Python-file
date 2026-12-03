import turtle
from colorsys import hsv_to_rgb as hsv
t = turtle.Turtle()
turtle.bgcolor("black")
t.speed(0); t.width(3)
for i in range(36):
    j = i % 9 - 4
    t.pencolor(hsv(i / 36, 1, 1))
    t.penup(); t.goto(0, 0)
    t.setheading(i // 9 * 90); t.forward(100)
    t.left(90); t.forward(j * 20); t.right(90)
    t.pendown(); t.dot(8); t.forward(40)
    t.left(45 * (j > 0) - 45 * (j < 0))
    t.forward(30 + abs(j) * 12); t.dot(14)
for s in range(200, 20, -10):
    t.pencolor(hsv(s/220, 1, 1))
    t.penup(); t.goto(-s/2, -s/2)
    t.setheading(0); t.pendown()
    for k in range(4): t.forward(s); t.left(90)
turtle.done()
    
    
