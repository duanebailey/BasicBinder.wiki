from ambrosia import *


def tree(n):
    g = Group()
    g.add(cone, translate(0, 50, 0)*scale(.1, 1, .1))
    if n != 0:
        branch = tree(n-1)
        g.add(branch, scale(.6)*zRot(80)*translate(0, 33, 0))
        g.add(branch, scale(.5)*zRot(-80)*translate(0, 65, 0))
        g.add(branch, scale(.3)*zRot(80)*translate(0, 95, 0))
    return g


scene.add(tree(7), greenPlaster)

camera.shoot()
