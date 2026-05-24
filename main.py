from turtle import Screen
import time

# Personal Classes
from player import Player
from car import Car

screen = Screen()
screen.colormode(255)
screen.title("Cross Game!")
screen.screensize(800, 800)
screen.tracer(0)
screen.listen()


# Create Player and Bind key with the movement
player = Player()

screen.onkey(player.move_up, "Up")

car = Car()

game_on = True

while game_on:
    car.move()
    screen.update()
    time.sleep(0.1)

screen.exitonclick()
