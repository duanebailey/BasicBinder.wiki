from ambrosia import *

pcpaper = Material()
pcpaper.surfaceImage('purpleCow')

# the board will hold six images of cows: three across, two up
board3d = raisePoly([(-150, -225), (150, -225), (150, 225), (-150, 225)])
leftBoard = (translate(-150, 0, 0)*yRot(-60) *
             translate(-150, 0, 0)).mapPoly(board3d)
rightBoard = (translate(150, 0, 0)*yRot(60) *
              translate(150, 0, 0)).mapPoly(board3d)

leftBoardUV = [[0, 0], [.33333, 0], [.33333, 1], [0, 1]]
centerBoardUV = [[0.33333, 0], [0.66667, 0], [0.66667, 1], [0.33333, 1]]
rightBoardUV = [[0.66667, 0], [1, 0], [1, 1], [0.66667, 1]]

# add the polygon and its corresponding UV coordinates
wall = Mesh()
wall.addUVPoly(board3d, centerBoardUV)
wall.addUVPoly(leftBoard, leftBoardUV)
wall.addUVPoly(rightBoard, rightBoardUV)

# add wallpaper to the wall
wall.material(pcpaper)

scene.add(wall, scale(0.5))
scene.add(bulb, translate(0, 0, -300))
camera.shoot(scene)
