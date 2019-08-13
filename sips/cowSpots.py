# Simple construction of spotlights: feathered yellow on left, hard purple, right.
from ambrosia import *

pcpaper = Material()
pcpaper.surfaceImage('purpleCow')

# the board will hold six images of cows: three across, two up
board3d = raisePoly([(-150, -100), (150, -100), (150, 100), (-150, 100)])
boarduv = [[0, 0], [1, 0], [1, 1], [0, 1]]

# add the polygon and its corresponding UV coordinates
wall = Mesh()
wall.addUVPoly(board3d, boarduv)

# add wallpaper to the wall
wall.material(pcpaper)

# two lights:
softYellow = Spotlight().color(yellow).intensity(1)
softYellow.pos((-150, 0, -150)).COI((-150, 0, 0))
softYellow.radius(10).falloff(10)

hardPurple = Spotlight().color(purple).intensity(1)
hardPurple.pos((150, 0, -150)).COI((150, 0, 0))
hardPurple.radius(10).falloff(0)

# First, clear out group
scene = Group()
scene.add(wall)
scene.add(softYellow)
scene.add(hardPurple)

camera.shoot(scene)
