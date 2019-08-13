from ambrosia import *

# build a cube using extrude.
square = [(-50,-50),(50,-50),(50,50),(-50,50)]
square3D = raisePoly(square)
front = translate(0,0,-50).mapPoly(square3D)

cube2 = extrude(front,translate(0,0,100))
scene.add(cube2,redPlaster)
camera.pos((-150,150,-200)).shoot()
