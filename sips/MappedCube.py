from ambrosia import *


def mappedCube(nx, ny, nz):
    cube = Mesh()
    front = [(-50, -50, -50), (50, -50, -50), (50, 50, -50), (-50, 50, -50)]
    uvbf = [[0, 0], [nx, 0], [nx, ny], [0, ny]]
    cube.addUVPoly(front, uvbf)
    cube.addUVPoly(yRot(180)(front), uvbf)

    top = [(-50, 50, -50), (50, 50, -50), (50, 50, 50), (-50, 50, 50)]
    uvtb = [[0, 0], [nx, 0], [nx, nz], [0, nz]]
    cube.addUVPoly(top, uvtb)
    cube.addUVPoly(zRot(180)(top), uvtb)

    left = [(-50, -50, 50), (-50, -50, -50), (-50, 50, -50), (-50, 50, 50)]
    uvlr = [[0, 0], [nz, 0], [nz, ny], [0, ny]]
    cube.addUVPoly(left, uvlr)
    cube.addUVPoly(yRot(180)(left), uvlr)

    return cube


m = Material().surfaceImage("checker2.png")

c = mappedCube(2, 3, 6)
scene.add(c, m, yRot(45)*xRot(-45))
scene.add(bulb, translate(-100, -100, -100))
scene.add(bulb, translate(100, -100, -100))

camera.shoot()
