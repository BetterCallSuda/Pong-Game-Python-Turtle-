from turtle import Turtle, Screen

screen = Screen()

class Paddle(Turtle):

    def __init__(self, x, y):
        super().__init__()
        self.shape("square")
        self.color("White")
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.penup()
        self.goto(x, y)
        self.move_up_active = False
        self.move_down_active = False
        self.speed_value = 20


    def move_up(self):
        """Continuously move up while key is pressed"""
        if self.move_up_active:
            new_y = self.ycor() + self.speed_value
            if new_y < 250:  # stay inside screen
                self.goto(self.xcor(), new_y)
            screen.ontimer(self.move_up, 50)  # keep moving every 50ms

    def move_down(self):
        """Continuously move down while key is pressed"""
        if self.move_down_active:
            new_y = self.ycor() - self.speed_value
            if new_y > -250:
                self.goto(self.xcor(), new_y)
            screen.ontimer(self.move_down, 50)

    def start_move_up(self):
        self.move_up_active = True
        self.move_up()

    def stop_move_up(self):
        self.move_up_active = False

    def start_move_down(self):
        self.move_down_active = True
        self.move_down()

    def stop_move_down(self):
        self.move_down_active = False