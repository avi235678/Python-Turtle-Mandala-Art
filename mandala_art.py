import turtle

s = turtle.Screen()
s.bgcolor('#262626')

t = turtle.Turtle()
t.speed(0)

col = ('#ED7B64', '#6E544F', '#592F2F', '#6E382E')

for n in range(5):
    t.pencolor(col[n % 4])
    for x in range(8):
        t.speed(x + 10)
        for i in range(2):
            t.pensize(2)
            t.circle(80 + n * 20, 90)
            t.lt(90)
        t.lt(45)

s.exitonclick()