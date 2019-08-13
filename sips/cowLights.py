# Simple construction of two lights: yellow on left, purple on right
from ambrosia import *

pcpaper = Material()
pcpaper.surfaceImage('purpleCow')

# the board will hold six images of cows: three across, two up
board3d = raisePoly([(-150, -100), (150, -100), (150, 100), (-150, 100)])
boarduv = [[0, 0],     [1, 0],     [1, 1],    [0, 1]]

# add the polygon and its corresponding UV coordinates
wall = Mesh()
wall.addUVPoly(board3d, boarduv)

# add wallpaper to the wall
wall.material(pcpaper)

# two lights:
olYellar = Light().color(yellow).intensity(1)
purpLight = Light().color(purple).intensity(1)

# First, clear out group
scene = Group()
scene.add(wall)
scene.add(olYellar, translate(-150, 0, -150))
scene.add(purpLight, translate(150, 0, -150))

camera.shoot(scene)
