import turtle
t = turtle.Turtle()
turtle.bgcolor("black")
t.speed(0)
colors = ["#ff00ff", "#00ffff", "#ffff00", "#ff66cc", "#00ffcc"]
for i in range(36):
    t.color(colors[i % 5])
    for j in range(6):
        t.circle(60 + j * 10)
    t.right(10)
t.hideturtle()
turtle.done()    
