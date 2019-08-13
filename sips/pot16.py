from ambrosia import *

outline2d = [(0, 0), (30, 0), (60, 80), (50, 80), (20, 10), (0, 10)]
outline3d = raisePoly(outline2d)

pot = sweep(outline3d, 5)
scene.add(pot, redPlaster)
scene.add(bulb, translate(0, 150, 0))

camera.pos(xRot(70)).shoot(scene)
