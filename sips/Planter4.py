from ambrosia import *

profile = [(0,0),(50,0),(75,50),(65,50),(30,10),(0,10)]
profile3D = raisePoly(profile)
planter = Spindle()
planter.profile(profile3D)

scene.add(planter,redPlaster)
camera.pos(xRot(55)).shoot()
