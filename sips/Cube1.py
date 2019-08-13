from ambrosia import *

# constructing a square, one face at a time.
square = [(-50,-50),(50,-50),(50,50),(-50,50)]
square3D = raisePoly(square)
front = (translate(0,0,-50)).mapPoly(square3D)

cube = Mesh()
cube.addPoly(front)
cube.addPoly(translate(0,0,100).mapPoly(front))
cube.addPoly(yRot(90).mapPoly(front))
cube.addPoly(yRot(-90).mapPoly(front))
cube.addPoly(xRot(90).mapPoly(front))
cube.addPoly(xRot(-90).mapPoly(front))

scene.add(cube,bluePlaster)

camera.pos((-150,150,-200)).shoot(scene)
