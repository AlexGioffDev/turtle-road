from turtle import Screen
import time
import random

# Personal Classes
from player import Player
from car import Car
from ui import UI

screen = Screen()
screen.colormode(255)
screen.title("Cross Game!")
screen.screensize(800, 800)
screen.tracer(0)
screen.listen()


# Create Player and Bind key with the movement
player = Player()

screen.onkey(player.move_up, "Up")

ui = UI()


LINES = [-360, -240, -120, 120, 240, 360, 450, 0]
cars = []

SPAWN_TIME = 8
LEVEL = 1
car_time = 0


def gen_cars():
    for line in LINES:
        car = Car(line)
        cars.append(car)


gen_cars()

game_on = True

while game_on:
    for car in cars:
        car.move()
        cars_to_remove = []
        for car in cars:
            if car.xcor() < -720:
                cars_to_remove.append(car)
        for car in cars_to_remove:
            car.hideturtle()
            cars.remove(car)

    screen.update()
    time.sleep(0.1)

    car_time += 1

    if car_time == SPAWN_TIME:
        line = random.choice(LINES)
        car = Car(line)
        cars.append(car)
        car_time = 0

    for car in cars:
        if car.distance(player.player) < 50:
            ui.reset()
            SPAWN_TIME = 8
            time.sleep(1)
            player.position_player()

    if player.player.ycor() >= 560:
        ui.upgrade_level()
        SPAWN_TIME -= 1
        if SPAWN_TIME == 0:
            SPAWN_TIME = 8
            ui.reset()
        car_time = 0
        time.sleep(1)
        player.position_player()
        for car in cars:
            car.hideturtle()
        cars.clear()
        cars_to_remove.clear()
        gen_cars()


screen.exitonclick()
