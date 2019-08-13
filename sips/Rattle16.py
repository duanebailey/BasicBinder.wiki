from ambrosia import *
from ambrosia.zoo.teapot import Teapot

kettle = Teapot().material(redPlaster)

cage = Difference()
cage.add(cube)
cage.add(sphere, scale(1.2), yellowPlaster)

rattle = Group()
rattle.add(cage)
rattle.add(kettle, translate(0, -25, 0))

scene.add(rattle, bluePlaster, translate(-60, 0, 0))
scene.add(rattle, greenPlaster, translate(60, 0, 0))

scene.add(bulb, translate(0, 100, 0))
camera.pos(xRot(10))
camera.shoot(scene)
