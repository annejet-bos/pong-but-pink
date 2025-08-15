from turtle import Turtle, Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time

# Screen setup things
screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor('black')
screen.title("Pong")
screen.tracer(0)

# Create the paddles
r_paddle = Paddle((350, 0))
l_paddle = Paddle((-350, 0))

# Create the ball
ball = Ball()

#Create scoreboard
scoreboard = Scoreboard()

# Get the input from the keys to work
screen.listen()
screen.onkeypress(r_paddle.move_up, 'Up')
screen.onkeypress(r_paddle.move_down, 'Down')

screen.onkeypress(l_paddle.move_up, 'w')
screen.onkeypress(l_paddle.move_down, 's')

# While game is running, update the screen
game_is_on = True
while game_is_on:
    time.sleep(ball.move_speed)
    screen.update()

    ball.move()

    # Detect collision with the walls
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()


    # Detect collision with the paddle
    if ball.distance(r_paddle) < 50 and ball.xcor() > 320 or ball.distance(l_paddle) < 50 and ball.xcor() < -320:
        ball.bounce_x()


    # Detect when R paddle misses:
    if ball.xcor() > 380:
        ball.reset_position()
        scoreboard.l_point()

    # Detect when L paddle misses:
    if ball.xcor()< -380:
        ball.reset_position()
        scoreboard.r_point()



    # Detect who wins
    if scoreboard.l_score == 11:
        game_is_on = False
        scoreboard.winner = 'LEFT'
        scoreboard.game_over()
    elif scoreboard.r_score == 11:
        game_is_on = False
        scoreboard.winner = 'RIGHT'
        scoreboard.game_over()




screen.exitonclick()
