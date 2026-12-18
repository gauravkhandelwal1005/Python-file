import turtle

t = turtle.Turtle()
t.speed(0)

def square(size):
  for i in range(4):
    t.forward(size)
    t.left(90)

for i in range(36):
  square(90)
  t.left(10)

turtle.done()
