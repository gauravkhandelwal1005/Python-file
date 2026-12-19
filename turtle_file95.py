import turtle as t
t.bgcolor("#0d1324")
t.speed(0)
colors = ["cyan", "magenta",
          "violet", "gold"]
def carpet(x, y, s, n):
    if n == 0:
        t.penup()
        t.goto(x, y)
        t.color(colors[int(x + y) % 4])
        t.begin_fill()
        for i in range(4):
            t.forward(s)
            t.left(90)
        t.end_fill()
        return
    s /= 3
    for i in range(3):
        for j in range(3):
            if (i, j) != (1, 1):
                carpet(x + i * s, y + j * s,
                       s, n - 1)
carpet(-150, -150, 300, 4)
t.done()
                1111111111111111
