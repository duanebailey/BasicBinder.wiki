# Animation of dropping a ball
from ambrosia import *
from math import sin

environment.projectFolder('animations')  # where we store animations
image.fileName('BallDrop')  # name associated with frames and animation
image.viewResult(False)  # don't want to see intermediate results
image.frameNumber(0)  # start filming with frame 0

# drop a ball from 100 above to 0
scene.add(sphere, bluePlaster)
ball = scene[-1]  # ball is a reference to the addition of sphere to scene

# place the ball, allowing for compression:
# if the ball is higher than its radius, it's a sphere
# if the ball is lower than its radius, it compresses to put its
# base on the floor.
# The ball center is never allowed to drop below 30.


def placeBall(p):
    x, y, z = p

    # limit ball to 30 or above
    if y < 30:
        y = 30

    # compute y-scale for compressing the ball
    if y >= 50:
        ys = 1
    else:
        ys = y/50

    # this tells the ball *reference* to move to a particular place
    # after compression
    ball.absoluteXform(scale(1, ys, 1)*translate(x, y, z))


# Shoot frames: 3 sections lead to 3 bounces
camera.film(10, placeBall, ((-200, 0, 0), (-100, 200, 0), (0, 0, 0)))
camera.film(10, placeBall, ((0, 0, 0), (100, 150, 0), (200, 0, 0)))
camera.film(10, placeBall, ((200, 0, 0), (300, 100, 0), (400, 0, 0)))
camera.buildMovie()
