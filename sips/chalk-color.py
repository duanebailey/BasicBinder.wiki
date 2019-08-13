from ambrosia import *

scene = Group()
scene.add(bulb, translate(0, 150, -100))
scene.add(bulb, translate(-200, 150, -100))
scene.add(bulb, translate(200, 150, -100))

# place a collection of chalk across the stage:
n = 30         # 30 pieces
width = 450    # arrayed along 450 units of stage, left to righ

for itemNumber in range(0, n+1):
    # idiomatic expression (for now) for generating a range of values for x:
    dx = width/n
    x = -(width/2) + itemNumber*dx

    # generate a full range of hues (0 is the base hue, red)
    dh = 360/n
    hue = 0 + itemNumber*dh

    # chalk-specific material
    c = hsv2rgb((hue, 1, 1))
    mat = Material()
    mat.color(c)
    mat.type('plaster')

    # chalk: a cylinder with 1 blackboard use
    chalk = Difference()
    chalk.add(cylinder, scale(.1, 1, .1))
    chalk.add(cube,
              # move cutting face of cube to origin
              translate(0, 50, 0) *
              zRot(rand(-45, 45)) *        # ...tilt it
              # ......move it up to the point of cut
              translate(0, rand(25, 45), 0)
              )

    scene.add(chalk, translate(x, 0, 0), mat)

# A red bar across the back
bar = Cylinder()
t = scale(0.05, 10, 0.05)*zRot(90)
scene.add(cylinder, t*translate(0, 0, 50), redPlaster)

# A green bar across the front
scene.add(cylinder, t*translate(0, -40, -50), greenPlaster)

camera.shoot(scene)
