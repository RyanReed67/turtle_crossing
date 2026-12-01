import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard
from road import Road

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

road = Road()
player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(player.go_up, "w")
screen.onkey(player.go_down, "s")
screen.onkeypress(player.go_left, "a")
screen.onkeypress(player.go_right, "d")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    # screen.update()

    # car_manager.create_car()
    car_manager.move_cars()

    # Detect collision with car
    for car in car_manager.all_cars:
        if abs(car.xcor() - player.xcor()) < 29 and abs(car.ycor() - player.ycor()) < 19:
            game_is_on = False
            scoreboard.game_over()
            break

    # Detect successful crossing
    if game_is_on and player.is_at_finish_line():
        player.go_to_start()
        car_manager.level_up()
        scoreboard.increase_level()

    screen.update()



screen.exitonclick()
