# We do some basic mapping of bricks onto walls.
# May also be useful for wallpaper.
from ambrosia import *


def brick(w, h, d, uw, uh, ud):
    """Build a cube, w wide, h high, d deep, with uv space that spans
    uw in the x direction, uh in the y, ud in the z."""
    w2 = w/2
    h2 = h/2
    d2 = d/2
    result = Mesh()
    front = [(-w2, -h2, -d2), (w2, -h2, -d2), (w2, h2, -d2), (-w2, h2, -d2)]
    frontbackuv = [[0, 0], [uw, 0], [uw, uh], [0, uh]]
    # add front face
    result.addUVPoly(front, frontbackuv)
    # flip around to add back face
    result.addUVPoly(yRot(180)(front), frontbackuv)
    side = [(w2, -h2, -d2), (w2, -h2, d2), (w2, h2, d2), (w2, h2, -d2)]
    sideuv = [[0, 0], [ud, 0], [ud, uh], [0, uh]]
    # add right
    result.addUVPoly(side, sideuv)
    # add left
    result.addUVPoly(yRot(180)(side), sideuv)

    top = [(-w2, h2, -d2), (w2, h2, -d2), (w2, h2, d2), (-w2, h2, d2)]
    topbottomuv = [[0, 0], [uw, 0], [uw, ud], [0, ud]]
    # add right
    result.addUVPoly(top, topbottomuv)
    # add left
    result.addUVPoly(xRot(180)(top), topbottomuv)
    return result


bricks = Material().surfaceImage('purpleCow')

wall = brick(80, 20, 10, 8, 2, 1)
scene.add(wall, scale(5), bricks)
scene.add(bulb, translate(300, 0, 0))
camera.pos(xRot(20)*yRot(-45))
camera.shoot(scene)
