# Duane's efforts from February 18, 2014 (Lecture 4):
from ambrosia import *

# The game of Go has stones.  This is a go stone:
# Total dimensions: 75 diameter and 40 tall
goStone = Intersection()
goStone.add(sphere,translate(0,-30,0))
goStone.add(sphere,translate(0,30,0))
goStone.add(cylinder,scale(.75,1,.75))

scene.add(goStone,whitePlaster,translate(-50,0,0))
scene.add(goStone,grayPlaster,translate(50,0,0))

camera.pos(translate(0,0,200)).shoot()
