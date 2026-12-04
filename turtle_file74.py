import math
import turtle

t = turtle.Turtle()
s = turtle.Screen()
s.bgcolor("black")
t.speed(0)
t.width(1.5)
colors = ["spring green", "cyan", "lime", "aqua"]

for ring in range(25, 175, 25):
    for deg in range(0, 360, 15):
        t.color(colors[(ring + deg) % len(colors)])
        r1 = math.radians(deg)

        x = ring * math.cos(r1)
        y = ring * math.sin(r1)
        
        t.penup()
        t.goto(x, y)
        t.pendown()
        t.circle(ring * 0.4)
        
turtle.done()
