from ambrosia import *
from ambrosia.zoo.bunny import Bunny
b = Bunny()

glass = Material()
glass.color(hsv2rgb((120,.5,1))).diffuse(.8)
glass.transparency(.3).refraction(1.5)
glass.reflection(.1).specularity(.9)
glass.roughness(0.05)
plane = Plane()
scene.add(cone,translate(0,75,0),glass)
scene.add(sphere,translate(0,50,0)*scale(.5)*translate(0,0,200),bluePlaster)
scene.add(plane,whitePlaster)

camera.pos(xRot(5)).shoot()
