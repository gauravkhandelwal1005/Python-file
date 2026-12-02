import turtle
s = turtle.Screen()
s.setup(width = 1.0 ,height = 1.0)
s.title("Rainbow Neon Spiral")
s.bgcolor("black")
s.tracer(3)
t = turtle.Turtle()
t.speed(0)
t.hideturtle()
t.pensize(2)

colors = ["#7F0000", "#822222", "#E63900", "#FF4500",
          "#FF6600", "#FF8C00", "#FFC300", "#FF3366"]

for i in range(800):
    t.pencolor(colors[i % len(colors)])
    t.forward(i * 0.8)
    t.left(159)
    t.forward(i * 0.5)
    t.left(121)
turtle.done()
