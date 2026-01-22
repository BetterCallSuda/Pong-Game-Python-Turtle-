
from turtle import Turtle, Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time

screen = Screen()
screen.title("Pong")
screen.bgcolor("black")
screen.setup(800, 600)
screen.tracer(0)

score = Scoreboard()
pads_l= Paddle(-350, 0)
pads_r = Paddle(350,0)
ball = Ball()

# ---------------- KEY BINDINGS ---------------- #
screen.listen()

# Right paddle (Up/Down)
screen.onkeypress(pads_r.start_move_up, "Up")
screen.onkeyrelease(pads_r.stop_move_up, "Up")
screen.onkeypress(pads_r.start_move_down, "Down")
screen.onkeyrelease(pads_r.stop_move_down, "Down")

# Left paddle (W/S)
screen.onkeypress(pads_l.start_move_up, "w")
screen.onkeyrelease(pads_l.stop_move_up, "w")
screen.onkeypress(pads_l.start_move_down, "s")
screen.onkeyrelease(pads_l.stop_move_down, "s")


game_is_on = True
while game_is_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()

    #Detect collision with the wall
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    #Detect collision with the paddle
    if ball.distance(pads_r) < 50 and ball.xcor() > 320 or ball.distance(pads_l) < 50 and ball.xcor() < -320:
        ball.bounce_x()

    #Detect R paddle misses
    if ball.xcor() > 380:
        ball.reset_posi()
        score.l_point()


    # Detect L paddle misses
    if ball.xcor() < -380:
        score.r_point()
        ball.reset_posi()










screen.exitonclick()