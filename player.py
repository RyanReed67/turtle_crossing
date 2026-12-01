from turtle import Turtle

STARTING_POSITION = (0, -250)
MOVE_DISTANCE = 100
SIDE_LENGTH = 15
FINISH_LINE_Y = 250


class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.penup()
        self.go_to_start()
        self.setheading(90)
        self.color("#a6e56a")

    def go_up(self):
        self.forward(MOVE_DISTANCE)

    def go_down(self):
        if self.ycor() > STARTING_POSITION[1]:
            self.backward(MOVE_DISTANCE)

    def go_right(self):
        if self.xcor() < 260:
            self.setx(self.xcor() + SIDE_LENGTH)

    def go_left(self):
        if self.xcor() > -270:
            self.setx(self.xcor() - SIDE_LENGTH)

    def go_to_start(self):
        self.goto(STARTING_POSITION)

    def is_at_finish_line(self):
        if self.ycor() > FINISH_LINE_Y:
            return True
        else:
            return False

