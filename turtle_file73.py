from turtle import * 
import colorsys
import time
setup(width = 900, height = 700)
bgcolor("black")
speed(0)
delay(0)
hideturtle()
tracer(0, 0)
pensize(2)
scale = 0.55
for i in range(500):
    r, g, b = colorsys.hsv_to_rgb((i * 0.003) % 1, 1.0, 1.0)
    color(r, g, b)
    goto(0, 0)
    pendown()
    setheading(i * 137.5)
    forward(i * 0.8 * scale)
    circle(i * 0.1 * scale)
    right(45)
    forward(i * 0.2 * scale)
    update()
    time.sleep(0.01)
done()
