# import turtle

# # Set up the screen
# screen = turtle.Screen()
# screen.bgcolor("white")

# # Set up the turtle
# flower = turtle.Turtle()
# flower.shape("turtle")
# flower.speed(10)  # Fast drawing speed
# flower.width(2)  # Set the width of the pen

# # Function to draw a petal
# def draw_petal():
#     flower.color("blue")
#     flower.circle(100, 60)  # Draw a circle arc (radius, angle)
#     flower.left(120)
#     flower.circle(100, 60)
#     flower.left(120)


# def draw_petal():
#     flower.color("blue")
#     flower.circle(100, 60)  # Draw a circle arc (radius, angle)
#     flower.left(120)
#     flower.circle(100, 60)
#     flower.left(120)

# # Function to draw the flower
# def draw_flower():

#     for _ in range(6):  # Draw 6 petals
#         draw_petal()
#         flower.left(60)  # Rotate the turtle to draw the next petal

# # Draw the flower
# draw_flower()

# # Draw the center of the flower
# flower.penup()
# flower.goto(0, -20)
# flower.pendown()
# flower.color("yellow")
# flower.begin_fill()
# flower.circle(20)  # Small circle in the center
# flower.end_fill()

# # Hide the turtle and show the result
# flower.hideturtle()

# # Keep the window open
# turtle.done()




# import turtle
# import colorsys

# t = turtle.Turtle()
# t.speed(0)
# t.width(2)
# turtle.bgcolor("black")

# # Animation
# h = 0  # hue value

# for i in range(300):
#     # Color cycling using HSV → RGB
#     color = colorsys.hsv_to_rgb(h, 1, 1)
#     t.pencolor(color)
#     h += 0.005

#     t.forward(i * 0.2)
#     t.left(59)
#     t.circle(60)

# turtle.done()


# import turtle
# import colorsys

# t = turtle.Turtle()
# t.speed(0)
# t.width(2)
# turtle.bgcolor("black")

# h = 0  # starting hue

# for i in range(360):
#     # color change
#     r, g, b = colorsys.hsv_to_rgb(h, 1, 1)
#     t.pencolor(r, g, b)
#     h += 0.005

#     t.forward(i * 0.5)
#     t.left(59)
#     t.circle(50)

# turtle.done()


# import turtle

# t = turtle.Turtle()
# t.speed(0)
# colors = ["red", "blue", "green", "yellow", "purple"]

# for i in range(5):
#     t.pencolor(colors[i])
#     t.forward(100)
#     t.left(72)

# turtle.done()


# import turtle
# import colorsys
# import math

# # Screen setup
# screen = turtle.Screen()
# screen.bgcolor("black")
# screen.title("Advanced Python Animation")
# screen.tracer(0)  # Fast animation

# # Turtle setup
# t = turtle.Turtle()
# t.speed(0)
# t.width(2)

# # Generator for colors (HSV -> RGB)
# def color_gen():
#     h = 0
#     while True:
#         r, g, b = colorsys.hsv_to_rgb(h, 1, 1)
#         h += 0.005
#         if h > 1:
#             h = 0
#         yield (r, g, b)

# colors = color_gen()

# # Class for a rotating flower
# class Flower:
#     def __init__(self, radius, petal_count):
#         self.radius = radius
#         self.petal_count = petal_count
#         self.angle = 0

#     def draw(self):
#         for i in range(self.petal_count):
#             t.pencolor(next(colors))
#             t.penup()
#             t.goto(0, 0)
#             t.forward(self.radius)
#             t.pendown()
#             t.circle(30, 60)  # Petal arc
#             t.penup()
#             t.goto(0, 0)
#             t.left(360 / self.petal_count)

# # Create flower object
# flower = Flower(150, 12)

# # Animation loop
# for frame in range(360):
#     t.clear()
#     t.right(1)  # Rotate the whole flower
#     flower.draw()
#     screen.update()

# turtle.done()






# video banana hai



# import turtle
# import colorsys
# import math
# import random

# # Screen setup
# screen = turtle.Screen()
# screen.bgcolor("black")
# screen.title("Rainbow Flower Garden")
# screen.tracer(0)

# # Turtle setup
# t = turtle.Turtle()
# t.hideturtle()
# t.speed(0)
# t.width(2)

# # Color generator
# def color_gen():
#     h = 0
#     while True:
#         r, g, b = colorsys.hsv_to_rgb(h, 1, 1)
#         h += 0.005
#         if h > 1:
#             h = 0
#         yield (r, g, b)

# colors = color_gen()

# # Flower class
# class Flower:
#     def __init__(self, x, y, radius, petals, speed):
#         self.x = x
#         self.y = y
#         self.radius = radius
#         self.petals = petals
#         self.speed = speed
#         self.angle = 0

#     def draw(self):
#         t.penup()
#         t.goto(self.x, self.y)
#         t.pendown()
#         t.setheading(self.angle)
#         for i in range(self.petals):
#             t.pencolor(next(colors))
#             t.penup()
#             t.goto(self.x, self.y)
#             t.forward(self.radius)
#             t.pendown()
#             t.circle(30, 60)
#             t.penup()
#             t.goto(self.x, self.y)
#             t.left(360 / self.petals)
#         self.angle += self.speed

# # Create initial flowers
# flowers = [Flower(random.randint(-200,200), random.randint(-200,200), random.randint(50,120), random.randint(5,12), random.uniform(0.5,2)) for _ in range(5)]

# # Add flower on mouse click
# def add_flower(x, y):
#     flowers.append(Flower(x, y, random.randint(50,120), random.randint(5,12), random.uniform(0.5,2)))

# screen.onclick(add_flower)

# # Animation loop
# while True:
#     t.clear()
#     for flower in flowers:
#         flower.draw()
#     screen.update()




# import turtle
# import random

# # Screen setup
# screen = turtle.Screen()
# screen.bgcolor("black")
# screen.title("Bouncing Balls Action Animation")
# screen.tracer(0)

# Ball class
# class Ball:
#     def __init__(self):
#         self.t = turtle.Turtle()
#         self.t.shape("circle")
#         self.t.color(random.random(), random.random(), random.random())
#         self.t.penup()
#         self.t.speed(0)
#         self.t.goto(random.randint(-200,200), random.randint(-200,200))
#         self.dx = random.choice([-3, 3])
#         self.dy = random.choice([-3, 3])

#     def move(self):
#         x, y = self.t.xcor(), self.t.ycor()
#         x += self.dx
#         y += self.dy
#         # Bounce from walls
#         if x > 300 or x < -300:
#             self.dx *= -1
#         if y > 300 or y < -300:
#             self.dy *= -1
#         self.t.goto(x, y)

# # Create multiple balls
# balls = [Ball() for _ in range(10)]

# # Animation loop
# while True:
#     for ball in balls:
#         ball.move()
#     screen.update()



# from turtle import *
# from colorsys import *

# tracer(10)
# b="black"
# bgcolor(b)
# pensize(3)
# h=0

# for i in range(200):
# color(hsv_to_rgb(1,h,1),b)
# h +=0.0030
# begin_fill()
# goto(0,0)
# up()
# circle(i,60)
# down()
# for j in range(6)
# fd(70)
# right(120)
# fd(90)
# right(360/2)
# end_fill()
# hideturtle()

from turtle import *
from colorsys import hsv_to_rgb

tracer(10)
bgcolor("black")
pensize(3)
colormode(1)  # Use 0-1 range for RGB
h = 0

for i in range(200):
    pencolor(hsv_to_rgb(1, h, 1))  # only pen color
    fillcolor("black")  # background color as fill
    h += 0.003
    begin_fill()
    goto(0, 0)
    up()
    circle(i, 60)
    down()
    for j in range(6):
        fd(70)
        right(120)
        fd(90)
        right(360/2)
    end_fill()

hideturtle()
done()
