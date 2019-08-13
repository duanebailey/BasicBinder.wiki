from ambrosia import *
from TinkerToy import mort

face2d = [(-50, 50), (50, 50), (50, -50), (-50, -50)]
face3d = raisePoly(face2d)
back = translate(0, 0, 50)(face3d)

wow = Mesh()
wow.addPoly(back)
wow.addPoly(yRot(-90)(back))  # left
wow.addPoly(xRot(90)(back))  # bottom
wow.material(mirrorMat).yRot(45).xRot(-20).scale(3)

scene.add(wow)
scene.add(mort)

camera.shoot(scene)