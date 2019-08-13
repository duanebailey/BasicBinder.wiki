from ambrosia import *

gold = Material().color((0.8, 0.7, 0))
gold.diffuse(1).reflection(0.3).specularity(1).roughness(0.05)

# number of sides in cross section
n = 3
cross = raisePoly(polygon(n))
cross = scale(.7)(cross)  # scale cross section down to 70%

l = []

for angle in range(0, 360+1, 1):
    t = zRot(angle/n)*translate(100, 0, 0)*yRot(angle)
    sect = t(cross)  # t.mapPoly(cross)
    l.append(sect)  # l = l + [sect]

sculpt = loft(*l)

scene.add(sculpt, xRot(-45), gold)

camera.shoot()
