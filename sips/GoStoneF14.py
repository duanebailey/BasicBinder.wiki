#
# (c)
from ambrosia import *
magicDiameter = .65
stone = Intersection()
stone.add(sphere, translate(0, 50, 0))
stone.add(sphere, translate(0, -20, 0))
stone.add(cylinder, scale(magicDiameter, 1, magicDiameter))

scene.add(stone, whitePlaster, scale(2))

camera.shoot(scene)
