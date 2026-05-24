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


LINES = [-360, -240, -120, 120, 240, 360, 450, 0]
cars = []

for line in LINES:
    car = Car(line)
    cars.append(car)


game_on = True

while game_on:
    for car in cars:
        car.move()
        if car.xcor() < -720:
            car.hideturtle()
            cars.remove(car)

    print(len(cars))
    screen.update()
    time.sleep(0.1)

screen.exitonclick()
