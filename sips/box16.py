from ambrosia import *

face2d = [(-50, 50), (50, 50), (50, -50), (-50, -50)]
face3d = raisePoly(face2d)
front = translate(0, 0, -50)(face3d)

box = Mesh()
box.addPoly(front)  # front
box.addPoly(yRot(90)(front))  # left
box.addPoly(yRot(-90)(front))  # right
box.addPoly(yRot(180)(front))  # back
box.addPoly(xRot(90)(front))  # top
box.addPoly(xRot(-90)(front))  # bottom

scene.add(box, bluePlaster)
camera.pos((300, 300, -300)).shoot(scene)