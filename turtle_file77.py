import turtle, colorsys
t = turtle.Turtle()
turtle.bgcolor("black")
t.speed(0)
t.width(2)
for i in range(36):
    c = colorsys.hsv_to_rgb(i / 36, 1, 1)
    t.pencolor(c)
    t.circle(150)
    t.left(10)
