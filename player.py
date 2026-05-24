from turtle import Turtle


class Player:

    def __init__(self):
        self.player = Turtle()
        self.player.shape("turtle")
        self.player.penup()
        self.player.shapesize(2)
        self.position_player()
        self.player.setheading(90)

    def position_player(self):
        self.player.goto(0, -550)

    def move_up(self):
        self.player.forward(20)
