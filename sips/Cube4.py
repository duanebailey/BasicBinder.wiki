from ambrosia import *
from math import sqrt

# we scale the polygon up by root-2 since the diameter, not the edge
# is length 100 for polygons.
crossSection = scale(sqrt(2)).mapPoly(raisePoly(polygon(4)))
cubie = Prism()
cubie.profile(crossSection)

scene.add(cubie,redPlaster)
camera.pos(xRot(45)).shoot(scene)
