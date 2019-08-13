# Placing stones along a curvy path.
# First, we break the path into separate S-curves
from ambrosia import *

# our pavers:
stone = Superellipsoid()
# rounded rectangle shape
stone.roundness(0.5, 0)
# flattened out
stone.scale(.1, .1, .01)
stoneMat = Material().color(hsv2rgb((200, 1, .7))).type(
    'plaster')  # dark blue-green

# Let's place 6 or 7 stones along a single S-segment
n = 15
# real paths are in the x-z plane; this one is in the x-y plane
p = raisePoly(morph(n, (-100, 0), (0, 60), (0, -60), (100, 0)))

# a single S-curve
segment = Group()

for (x, y, z) in p[:-1]:  # we place stones at all but the last place
    segment.add(stone, bluePlaster, translate(x, y, z))

# now, place one or more segments, 200 units apart
scene.add(segment, translate(-200, 0, 0))
scene.add(segment)
scene.add(segment, translate(200, 0, 0))
camera.getImage().aspectRatio(4)

camera.shoot(scene)
