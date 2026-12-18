import turtle as t
t.bgcolor("#0c0f20")
t.speed(0)
t.hideturtle()
def mid(a, b):
    return tuple((x + y) / 2
        for x, y in zip(a, b))
def draw(a, b, c, n):
    if n == 0:
        t.penup(); t.goto(a)
        t.pendown()
        for p in (b, c, a):
            t.goto(p)
        return
    ab, bc, ca = mid(a, b), \
        mid(b,c), mid(c, a)
    draw(a, ab, ca, n - 1)
    draw(ab, b, bc, n - 1)
    draw(ca, bc, c, n - 1)
draw((-100, -150), (180, -150),
    (0, 162), 5)
t.done()

    
