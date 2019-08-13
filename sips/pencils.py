# Building a case of pencils.
from ambrosia import *

# point-to-point distance in x-y plane


def dist2d(c0, c1):
    (x0, y0) = c0
    (x1, y1) = c1
    dx = x1-x0
    dy = y1-y0
    d = (dx*dx + dy*dy)**0.5
    return d


def someMaterial():
    m = Material()
    m.color(hsv2rgb((rand(0, 360), 1, 1)))
    m.diffuse(1)
    m.transparency(0)
    m.reflection(0.2)
    m.specularity(0)
    return m


# number of pencils
N = 160
# maximum radius
maxR = 5
# minimum diameter
minR = 1
# case height
height = 30
# case width
width = 100
# depth is 100
pencil = Cylinder().xRot(-90)  # a pencil 100 unit long

# this is the group of pencipls
box = Group()

# this is a list of references to pencils
members = []

# we keep trying until we have N pencils in the box.
while len(members) < N:
    # this pencil's radius
    rad = rand(minR, maxR)
    # pick x and y coordinates for center of pencil
    x = rand(rad-width/2, width/2-rad)
    y = rand(rad, height-rad)

    # now, check to see if this pencil overlaps another
    overlaps = False
    # check this new pencil against each member of the box
    for ref in members:
        # grab the member's center
        (rx, ry) = ref.get('center')
        # ...and their radius
        refRad = ref.get('radius')

        # compute distance between pencils
        distance = dist2d((x, y), (rx, ry))

        # if they're really close together: they overlap
        if distance < rad+refRad:
            overlaps = True
    # if noone overlaps, add the new pencil
    if not overlaps:
        box.add(pencil, someMaterial(), scale(
            rad/50, rad/50, 1)*translate(x, y, 0))
        lastItem = box[-1]
        lastItem.set('center', (x, y))
        lastItem.set('radius', rad)
        members.append(lastItem)

ball = Intersection()
ball.add(box)
ball.add(sphere)

scene.add(box)
camera.pos(translate(0, 0, 200)*yRot(30)*xRot(30))
camera.shoot(scene)
