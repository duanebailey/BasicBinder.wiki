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

# Shoot 5 successive frames.
ball.absoluteXform(translate(0, 100, 0))
camera.shoot()
ball.absoluteXform(translate(0, 75, 0))
camera.shoot()
ball.absoluteXform(translate(0, 50, 0))
camera.shoot()
ball.absoluteXform(translate(0, 25, 0))
camera.shoot()
ball.absoluteXform(translate(0, 0, 0))
camera.shoot()

camera.buildMovie()
