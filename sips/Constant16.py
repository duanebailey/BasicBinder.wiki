from ambrosia import *

rod = Cylinder()

rod.xRot(-90)

height = 25*(3**.5)
cover = Intersection()
cover.add(rod)
cover.add(rod, translate(50, 0, 0.1))
cover.add(rod, translate(25, height, 0.2))
cover.translate(-25, -height/3, 0).scale(5, 5, 0.1)

frame = Difference()
frame.add(cover)
frame.add(cover, scale(.9, .9, 2))

scene.add(frame, bluePlaster)
camera.shoot(scene)
