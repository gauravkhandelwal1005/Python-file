import turtle, colorsys, math, random
random.seed(7)
t = turtle.Turtle()
turtle.bgcolor("black")
t.speed(0)
t.pensize(7)
t.pencolor("orange")
t.penup()
t.goto(0, -66)
t.pendown()
t.circle(66)
t.penup()
for i in range(1800):
    r = 72 + i * 0.13 + random.uniform(0, 12)
    a = (i % 4) * math.pi / 2 + r * 0.022
    a += random.uniform(-0.25, 0.25)
    h = (0.15 - (r - 70) / 480) % 1
    t.goto(r * math.cos(a), r * math.sin(a))
    c = colorsys.hsv_to_rgb(h, 0.9, 1)
    t.dot(2 + r / 40, c)
turtle.done()
