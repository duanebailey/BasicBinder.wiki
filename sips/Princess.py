# This is my first model: a snowman.
# (c) 2014 duane a. bailey
from ambrosia import *

scene.add(sphere,whitePlaster)
scene.add(sphere,bluePlaster,scale(.2)*translate(0,50,0)*xRot(-110))
scene.add(sphere,redPlaster,scale(.2)*translate(0,50,0)*xRot(-90)*yRot(20.7))
scene.add(sphere,redPlaster,scale(.2)*translate(0,50,0)*xRot(-90)*yRot(-20.7))

scene.add(cone,yellowPlaster,scale(.45,.7,.45)*translate(0,80,0)*zRot(10))
scene.add(cone,mirrorMat,scale(.45,.7,.45)*translate(0,80,0)*zRot(-10))

#scene.add(sphere,whitePlaster,scale(.25)*translate(0,112.5,0))
# bulb.intensity(1)
camera.shoot(scene)
