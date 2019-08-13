from ambrosia import *

pcpaper = Material()
pcpaper.surfaceImage('purpleCow')

# the board will hold six images of cows: three across, two up
board3d = raisePoly([(-150, -100), (150, -100), (150, 100), (-150, 100)])
boarduv = [[0, 0],     [3, 0],     [3, 2],    [0, 2]]

# add the polygon and its corresponding UV coordinates
wall = Mesh()
wall.addUVPoly(board3d, boarduv)

# add wallpaper to the wall
wall.material(pcpaper)

scene.add(wall)
scene.add(bulb, translate(0, 0, -300))
camera.shoot(scene)
