# A model that plays with materials
from ambrosia import *

# the stage:
plane = Plane()

stage = Group()
stage.add(plane,whitePlaster)
stage.add(plane,mirrorMat,xRot(-90)*translate(0,0,500))

# the lighting setup
lighting = Group()
lighting.add(bulb,translate(0,300,-300))
lighting.add(bulb,translate(-300,300,0))
lighting.add(bulb,translate(300,300,0))

# typical "tribe member"
ball = Sphere()
ball.scale(.5)
ball.translate(0,25,0)
ball.scale(.4,1,.4)

# we build a group with a ball at each of the
# angles from 0 to 180 (inclusive), every 10 degrees
tribe = Group()
for angle in range(0,180+1,10):
    # pick a random height
    t = scale(1,rand(1,2),1)

    # rotate the ball around the origin based on angle
    t = t*translate(200,0,0)*yRot(-angle) # placement

    # now, construct a new material
    m = Material()
    # we pick a pastel color whose hue ranges from 0 to 360
    m.color(hsv2rgb([angle*2,.5,1]))
    #m.transparency(0) # and, thus, no refraction
    #m.reflection(.5)
    #m.roughness(0.05)
    #m.specularity(0.5)
    # uncomment this for transparent materials
    # since angle ranges from 0 to 180, the following is 0 to 1
    #m.transparency(angle/180)
    #m.refraction(1.5)
    #m.roughness(0.05)
    #m.specularity(0)
    #m.reflection(0)
    tribe.add(ball,t,m)

# Here is an object behind the tribe members to observe
# any transparency
log = Cylinder()
log.material(bluePlaster)
log.zRot(-90).translate(0,50,0).scale(4.5,.25,.25)

# build up the scene
scene = Group()
scene.add(lighting)
scene.add(stage)
scene.add(tribe)
scene.add(log,translate(0,0,250))


# uncomment the following to get the best pictures
#image.antiAlias(1)

# lift default camera straight up
camera.pos(translate(0,200,0))
camera.shoot(scene)
