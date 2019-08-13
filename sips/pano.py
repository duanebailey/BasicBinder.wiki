# Here, we develop a semi-circular panoramic screen.

from ambrosia import *

# this constant is useful for approximating the curvature of a circle
# with a cubic Bezier curve.
c = .552

# for example, the following constructs a quarter-circle prism:
outline = raisePoly([(0, 100), (c*100, 100), (100, c*100), (100, 0),
                     (100, 0), (100, 0), (0, 0), (0, 0),
                     (0, 0), (0, 0), (0, 100), (0, 100)])

quarter = Prism()
quarter.profile(outline)
quarter.bezier()

# Constructing a semi-circular PatchMesh.
# The screen extends from (-100,0,0) through (0,0,100), to (100,0,0).
# We construct this in two parts: two quarter-circle screens, left and right

# Suppose you have a panoramic image that is width pixels wide, and height
# pixels high (this image was scaled down to fit on the server; your iPhone
# panorama will be considerably larger).
width = 2000  # pixels
height = 498  # pixels

# The screen spans pi*100 units, horizontally.  Since the
# is width pixels wide, there are width/(pi*100) pixels mapped to each running
# unit.  A similar density, vertically, yields:
h = height*((pi*100)/width)

# Of course, only half extends above the horizon:
h = h/2  # 39.08

# Now, we design the patch.  The top row is the curve along the top
# of the left screen.  The bottom row describes the bottom edge.
# Because these curves are duplicated as "control curves", it is linear
# top to bottom.
screenPatch = [(-100, h, 0), (-100, h, c*100), (-100*c, h, 100), (0, h, 100),
               (-100, h, 0), (-100, h, c*100), (-100*c, h, 100), (0, h, 100),
               (-100, -h, 0), (-100, -h, c*100), (-100*c, -h, 100), (0, -h, 100),
               (-100, -h, 0), (-100, -h, c*100), (-100*c, -h, 100), (0, -h, 100)]

# The UV coordinates mapping the left side of the photo to the left screen
leftUV = [[0, 1], [.5, 1], [.5, 0], [0, 0]]
# The UV coordinates mapping the right side of the photo to the left screen
rightUV = [[0.5, 1], [1, 1], [1, 0], [0.5, 0]]

# Build the screen
screen = PatchMesh()
screen.addUVPatch(screenPatch, leftUV)
# The right screen is simply the left, rotated
screen.addUVPatch(yRot(90)(screenPatch), rightUV)

# We'll use the class.png image in your images folder
roomMat = Material().surfaceImage('class')
scene.add(screen, roomMat)

# add a bulb at the origin to light the scene
scene.add(bulb)

# set up for a movie:
environment.projectFolder('frames')
image.fileName('room')
image.frameNumber(0)
image.viewResult(False)


def adjustCamera(a):
    """Adjust camera so it's rotated by 'a' degrees."""
    # very close to, but not, the origin
    camera.pos((0, 0, -1))
    camera.pos(yRot(a))


# start filming:
camera.film(20, adjustCamera, (-90, 90))

# always build a movie!
camera.buildMovie()
