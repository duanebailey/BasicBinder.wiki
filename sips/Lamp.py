# A checkerboard-image-producing Tiffany lamp.
# (c) 2014 duane a. bailey
from ambrosia import *

# The idea, here, is to design an approach to constructing a Tiffany
# stained-glass lamp that casts an image on the ceiling.  Here, the
# proof-of-concept is a checkerboard pattern, but the technique will work
# with arbitrary images constructed from polygonal pieces.

# Our lamp is constructed from blue and yellow glass.  This makes use of the
# four-component color specification; see the stained-glass lab handout for
# details on the transmissive value at the end.
blueGlass = Material().color((0, 0, 1, .1))
blueGlass.transparency(.5).refraction(1.5)
blueGlass.reflection(.1).roughness(0.05).diffuse(.8)

yellowGlass = Material().color((1, 1, 0, .1))
yellowGlass.transparency(.5).refraction(1.5)
yellowGlass.reflection(.1).roughness(0.05).diffuse(.8)

# The purpose of this section of the code is to construct the desired
# image.  The "view" list, here, is made up a several pairs describing
# polygons in the image.  The first element of the pair is a polygon
# in its desired image location.  In this model, the polygon is in the y=300
# plane, and all polygons are squares.  The second element of the pair
# is the type of glass you wish to use to cast this part of the image.
# Typically, these glasses are hand-designed.

# Because we're constructing a checkerboard, two nested loops form the
# view list.  In a more general image, this might be many lines of hand-tuned
# outlines and hand-crafted colored glass.  In either case, the product is
# "view", a list of pairs.
view = []
for row in range(0, 9):
    for col in range(0, 9):
        # compute the offsets for rows and columns
        dc = (col-4)*30
        dr = (row-4)*30
        # this is the outline, but centered in the xz plane, y=0.
        outline = [(-15, 0, -15), (15, 0, -15), (15, 0, 15), (-15, 0, 15)]
        # lift the outline and shift it into position
        outline = translate(dc, 300, dr)(outline)
        # add the outline-material tuple to the list.  Here, the material
        # depends on where it's located
        view.append((outline,
                     blueGlass if (row+col) % 2 == 0 else yellowGlass))

# This function constructs a pyramid.  The base of the pyramid is p and
# the "point" is the origin.  We can think of this as the "light cone" or
# "light shadow" cast by a light at the origin, extending to the ceiling.
# We'll use this to determine where the corresponding pane of glass is
# in the lampshade.


def pyramid(p):
    result = Mesh()
    # add the base
    result.addPoly(p)

    # add the sides - there are l of them
    l = len(p)
    for ai in range(l):
        a = p[ai]
        b = p[(ai+1) % l]
        result.addPoly([a, b, (0, 0, 0)])
    return result


# a quick draft of the Bezier profile of the spindled lamp form
lampOutline = [(0, 100, 0), (25, 100, 0), (25, 55, 0), (50, 50, 0),
               (50, 50, 0), (25, 50, 0), (25, 90, 0), (0, 90, 0)]

# construct the lamp form.  No material is provided here; we'll add that later
lampForm = Spindle()
lampForm.profile(lampOutline).bezier()

# The lamp is constructed of a number of light 'pane's.
lamp = Group()
for (outline, material) in view:
    # construct the pane of glass that will cast the outline; made of material
    lightCone = pyramid(outline)
    pane = Intersection()
    pane.add(lightCone)
    pane.add(lampForm)
    # pane is now just the portion of the lamp needed to cast the outline
    # Add it to the lamp
    lamp.add(pane, material)

# Turn out the ligths
scene = Group()
# Turn up the standard light bulb (designed at the origin)
bulb.intensity(1)

# Add the bulb to the scene, at the origin
scene.add(bulb)

# Add the lamp:
scene.add(lamp)

# Add a ceiling:
scene.add(Plane(), translate(0, 300, 0), whitePlaster)

# Shoot!
camera.pos(xRot(-50)).shoot(scene)
