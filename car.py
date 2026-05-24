from turtle import Turtle
import random


class Car(Turtle):

    def __init__(self, pos_y):
        super().__init__()
        self.shape("square")
        self.setheading(180)
        self.shapesize(random.randint(2, 3), random.randint(4, 8))
        self.color(self.random_color())
        self.penup()
        self.goto(620, pos_y)

    def random_color(self):
        r = random.randint(0, 220)
        g = random.randint(0, 220)
        b = random.randint(0, 220)

        return (r, g, b)

    def move(self):
        speed = random.randint(20, 40)
        self.forward(speed)
