from ambrosia import *

scene = Group()
scene.add(bulb, translate(0, 150, -100))
scene.add(bulb, translate(-200, 150, -100))
scene.add(bulb, translate(200, 150, -100))

# place a collection of chalk across the stage:
n = 10         # 30 pieces
width = 450    # arrayed along 450 units of stage, left to righ

bar = Cylinder().scale(0.1, 10, 0.1).material(yellowPlaster)
for itemNumber in range(0, n+1):
    # idiomatic expression (for now) for generating a range of values for x:
    dx = width/n
    x = -(width/2) + itemNumber*dx

    # modify refraction, left (1.0) to right (2.5)
    dref = 1.5/n
    ref = 1+itemNumber*dref

    # chalk-specific material
    mat = Material()
    mat.color((0, 0, 1))
    mat.diffuse(0.9)
    mat.transparency(0.7)
    mat.refraction(ref)

    # chalk: a cylinder with 1 blackboard use
    ball = Sphere().scale(.3)
    scene.add(ball, translate(x, 0, 0), mat)

    # A bar behind each
    scene.add(bar, translate(x*1.1, 0, 50))

camera.shoot(scene)
