from turtle import *
screen = Screen()
screen.setup(width = 1.0, height = 1.0)
screen.bgcolor("black")
screen.title("Pastel Rainbow Spiral")
speed(0)
tracer(2)
colors = [
    "#FF6B6B",
    "#FF8E53",
    "#FFB347",
    "#F4A261",
    "#2EC4B6",
    "#00B4D8",
    "#48CAE4",
    "#4361EE",
    "#7B2CBF",
    "#E76FAD"
]
x = 1
while x < 700:
    pencolor(colors[x % len(colors)])
    fd(50 + x)
    rt(108.3)
    x += 1
update()
exitonclick()
