from turtle import Turtle

GRASS_COLOR = "#327b43"
ROAD_COLOR = "#343840"
LINE_COLOR = "#eeeeee"


class Road(Turtle):

    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.speed(0)
        self.draw_road()

    def draw_rectangle(self, x, y, width, height, color):
        self.goto(x, y)
        self.setheading(0)
        self.color(color)
        self.begin_fill()

        for _ in range(2):
            self.forward(width)
            self.right(90)
            self.forward(height)
            self.right(90)

        self.end_fill()

    def draw_road(self):
        # Starting and finishing grass
        self.draw_rectangle(-300, 300, 600, 100, GRASS_COLOR)
        self.draw_rectangle(-300, -200, 600, 100, GRASS_COLOR)

        # Asphalt
        self.draw_rectangle(-300, 200, 600, 400, ROAD_COLOR)

        # Dashed lane markings
        self.color(LINE_COLOR)
        self.pensize(3)

        for y in [-100, 0, 100]:
            self.goto(-300, y)
            self.setheading(0)

            for _ in range(12):
                self.pendown()
                self.forward(25)
                self.penup()
                self.forward(25)

        # Solid road boundaries
        for y in [-200, 200]:
            self.goto(-300, y)
            self.pendown()
            self.goto(300, y)
            self.penup()
