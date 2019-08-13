from ambrosia import *

# build a cube using sweep!
# This cube is oriented so one diameter is along the x-axis
from math import sqrt
s2 = sqrt(2)
radius = [(0,-50),(50*s2,-50),(50*s2,50),(0,50)]
radius3D = raisePoly(radius)

cube2 = sweep(radius3D,4)
scene.add(cube2,redPlaster)
camera.pos(translate(0,200,0)).shoot()
