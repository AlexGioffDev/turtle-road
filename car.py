from turtle import Turtle
import random


class Car(Turtle):

    def __init__(self):
        super().__init__()
        self.shape("square")
        self.setheading(180)
        self.shapesize(random.randint(2, 3), random.randint(3, 5))
        self.color(self.random_color())
        self.penup()
        self.goto(580, random.randint(-520, 520))

    def random_color(self):
        r = random.randint(0, 220)
        g = random.randint(0, 220)
        b = random.randint(0, 220)

        return (r, g, b)

    def move(self):
        self.forward(20)
