import turtle

screen = turtle.Screen()
screen.title("Python Turtle Online")
screen.bgcolor("#0f172a")
screen.setup(900, 560)

artist = turtle.Turtle()
artist.speed(1)
artist.hideturtle()
artist.pensize(2)

palette = [
    "#38bdf8", "#818cf8", "#c084fc",
    "#f472b6", "#fb7185", "#facc15",
    "#34d399", "#2dd4bf",
]

def move_to(x, y):
    artist.penup()
    artist.goto(x, y)
    artist.pendown()

def draw_petal(color):
    artist.color(color)
    artist.begin_fill()
    for _ in range(2):
        artist.circle(90, 60)
        artist.left(120)
    artist.end_fill()
    
move_to(0, -40)
for i in range(24):
    draw_petal(palette[i % len(palette)])
    artist.right(15)

# Center highlight
move_to(0, -22)
artist.color("#f8fafc", "#fbbf24")
artist.begin_fill()
artist.circle(22)
artist.end_fill()

# Decorative dots around the drawing
artist.pensize(1)
for i, color in enumerate(palette):
    artist.setheading(i * 45)
    artist.penup()
    artist.forward(190)
    artist.pendown()
    artist.dot(18, color)
    artist.penup()
    artist.goto(0, -40)

move_to(-205, -230)
artist.color("#e2e8f0")
artist.write("Python turtle in the browser", font=("Arial", 18, "bold"))

turtle.done()
