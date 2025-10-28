import turtle
from turtle import*
t= Turtle()
t.shape('turtle')
t.speed (67)

def triangle(x):
    for i in range(3):
        t.forward(x)
        t.left(120)
triangle(200)

def square(x):
    for i in range (60):
        t.forward(x)
        t.left(90)
        t.forward(x)
        t.left(90)
        t.forward(x)
        t.left(x)
        t.right(5)
square(100)

def light(x):
    for i in range(100):
        t.forward(x)
        t.left(120)
        t.forward(x)
        t.left(120)
        t.forward(x)
        t.right(5)
light(200)


