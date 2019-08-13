from ambrosia import *

profile = [(5,0),(50,0),(75,50),(65,50),(30,10),(5,10)]
profile3D = raisePoly(profile)
planter = sweep(profile3D,7)

scene.add(planter,redPlaster)
camera.pos(xRot(55)).shoot()
