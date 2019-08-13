from ambrosia import *

profile2d = [ (0,0), (100,0), (20,50), (25, 100), # side
              (25,100), (25, 100), (0, 100), (0, 100), # top - straight line
              ]

profile3d = raisePoly(profile2d)

urn = Spindle()
urn.profile(profile3d)
urn.bezier()

scene.add(urn,yellowPlaster)

camera.shoot()
