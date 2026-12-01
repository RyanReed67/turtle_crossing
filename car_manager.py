from turtle import Turtle
import random

COLORS = [
    "#e35757",
    "#eab345",
    "#589de0",
    "#ae87dc",
    "#f28c45",
    "#45c4b0"
]
LANES = [
    {"y": -150, "direction": 1, "speed": 5 },
    {"y": -50, "direction": -1, "speed": 8 },
    {"y": 50, "direction": 1, "speed": 6 },
    {"y": 150, "direction": -1, "speed": 10 }
]
# STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 2
SCREEN_EDGE = 330
# SPAWN_CHANCE = 1 / 20


class CarManager(Turtle):
    def __init__(self):
        self.all_cars = []
        self.speed_multiplier = 1
        self.create_cars()

    def create_cars(self):
        for lane in LANES:
            count = random.randint(2, 4)
            direction = random.choice([-1, 1])
            spacing = (SCREEN_EDGE * 2) / count

            for i in range(count):
                car = Turtle("square")
                car.shapesize(stretch_wid=1, stretch_len=2)
                car.penup()
                car.color(random.choice(COLORS))

                x = -SCREEN_EDGE + (i * spacing)
                car.goto(x, lane["y"])

                car.direction = direction
                car.move_speed = lane["speed"]

                self.all_cars.append(car)

    def move_cars(self):
        for car in self.all_cars:
            new_x = (
                    car.xcor()
                    + car.direction
                    * car.move_speed
                    * self.speed_multiplier
            )

            if new_x > SCREEN_EDGE:
                new_x -= SCREEN_EDGE * 2

            elif new_x < -SCREEN_EDGE:
                new_x += SCREEN_EDGE * 2

            car.setx(new_x)
        # for car in self.all_cars:
        #     car.backward(self.car_speed)

    def level_up(self):
        self.speed_multiplier += 0.2
        for car in self.all_cars:
            car.hideturtle()
        self.all_cars.clear()
        self.create_cars()

