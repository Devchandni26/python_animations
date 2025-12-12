import turtle,colorsys
t=turtle.Turtle()
turtle.tracer(10)
t.pensize(2)
turtle.bgcolor("black")
t.goto(130,0)
hue=0.0

for i in range(240):
    color=colorsys.hsv_to_rgb(hue, 1, 1)
    t.color(color)
    t.fd(i)
    t.lt(88)
    t.lt(90)
    t.circle(150, 100)
    hue += 0.001
    t.hideturtle()
done()