from turtle import *
setup(width = 900, height = 700)
tracer(10)
bgcolor("black")
colors = ["white", "red"]
for i in range(180):
    color(colors[i % 2])
    rt(i)
    circle(150, i)
    fd(i)
    right(180)
    fd(i)
    hideturtle()
done()
