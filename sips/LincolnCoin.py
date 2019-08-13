# Making a Lincoln coin, in gold
from ambrosia import *

gold = Material()
gold.color((0.8, 0.7, 0)).diffuse(1)
gold.reflection(0.3).specularity(1).roughness(0.05)

# Make sure that the image, Lincoln.png, is black-surround, and stored in
# the images subfolder
abe = HeightField()
abe.image('Lincoln.png')
abe.scale(1, 0.05, 1)
abe.smooth(True)
abe.clipLevel(0.001)

# Building a basic coin.  Here's the bulk material.
blank = Cylinder()
blank.scale(1, 0.07, 1)

# Here's what stamps the coin, on both sides
stamp = Cylinder()
stamp.scale(0.95, 0.04, 0.95)

# Here's the coin, stamped both sides.  Everything: Guess-timated
coinBlank = Difference()
coinBlank.add(blank)
coinBlank.add(stamp, translate(0, 4, 0))
coinBlank.add(stamp, translate(0, -4, 0))

# Add abe to the front of the coin.  What goes on the back?
coin = Group()
coin.add(coinBlank)
coin.add(abe, translate(0, 4.5, 5))

# Tip for viewing
scene.add(coin, xRot(-45), gold)

camera.angle(30).shoot()
