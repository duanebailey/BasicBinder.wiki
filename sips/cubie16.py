from ambrosia import *

face2d = [(-50, 50), (50, 50), (50, -50), (-50, -50)]
face3d = translate(0, 0, -50)(raisePoly(face2d))

cubie = extrude(face3d, translate(0, 0, 100))  # translation from front to back

scene.add(cubie, redPlaster)
camera.pos((300, 300, -300)).shoot(scene)
