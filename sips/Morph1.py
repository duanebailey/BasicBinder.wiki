# Experimentation with morphing
from ambrosia import *
from math import sin

# Add 10 small balls to the scene

for p in morph(10,(-200,0,0),(200,0,0)):

    # method 1: break p into x,y, and z, then translate
    x,y,z = p
    scene.add(sphere,redPlaster,scale(.1)*translate(x,y,z))

    # uncomment for method 2: translate using p, directly
    # *p means: unpack p, use all its elements as arguments to translate
    # scene.add(sphere,redPlaster,scale(.1)*translate(*p))

camera.shoot()

