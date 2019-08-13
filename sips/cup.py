# Build a "rose cup", Bezier sides, swept top.
#
from ambrosia import *

# In the name of the rose, the magic constant 5
n = 5

# Here, the outline of the cup we have in mind:
outline = raisePoly([(0, 10), (0, 10), (45, 10), (45, 10),  # start inside
                     (45, 10), (60, 25), (70, 50), (70, 100),  # up the inside lip
                     (70, 100), (70, 100), (75, 100), (75, 100),  # across lip
                     (75, 100), (75, 50), (70, 20), (50, 0),  # down outside
                     (50, 0), (50, 0), (0, 0), (0, 0),  # base
                     (0, 0), (0, 0), (0, 10), (0, 10)])  # finish along axis

# we build a prism with cross section of pie-slice of cup
p = Prism().profile(outline).bezier().scale(1, 1, 1.5)

# cut a pie slice.  Make sure cutting tools are suffiently large and at origin
d = Difference()
d.add(p)
d.add(cube, translate(0, 0, 50)*scale(5)*yRot(-180/n))
d.add(cube, translate(0, 0, -50)*scale(5)*yRot(180/n))

# group slices around axis:
cup = Group()
for i in range(n):
    cup.add(d, yRot(i*360/n))

# showy material
silverMetal = Material().color(gray).diffuse(.7).reflection(.3).transparency(0)
silverMetal.specularity(1).roughness(0.05)

scene.add(cup, silverMetal)
# you knew this would happen:
scene.add(sphere, redPlaster, translate(
    0, 50, 0)*scale(.5)*translate(0, 10, 0))
# a table top
scene.add(Plane(), cyanPlaster)

# lighting
scene.add(bulb, translate(0, 400, 0))

# view from slightly above, smooth
camera.pos(xRot(45))
camera.getImage().antiAlias(1)
camera.shoot(scene)
