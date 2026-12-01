import turtle
p = turtle.Turtle()
s = turtle.Screen()
s.bgcolor("black")
p.pencolor("#7c909c")
p.speed(10)
colors = ("#9c3758", "#df8752", "#1a266b", "#156a12")

for n in range(5):
    p.pencolor(colors[n % 4])
    for x in range(8):
        p.pensize(2)
        
        for i in range(8):
            p.forward(100)
            p.right(45)
            
        p.right(45)
    p.right(72)
turtle.done()
