# Experimentation with morphing
from ambrosia import *
from math import sin

# Add 50 small balls to the scene
#                                  pos      angle hue  transparency
for ((x,z),angle,hue,tsp) in morph(50,
                                   ((-200,0),   0,   0,   0),
                                   ((0,0),   4*pi, 180, 0),
                                   ((200,0), 8*pi, 360, 1)):

    mat = Material()
    mat.color(hsv2rgb((hue,1,1)))
    mat.transparency(tsp)
    mat.refraction(1.5)
    mat.reflection(0.2)
    mat.diffuse(.8)
    pos = (x, 50*sin(angle), z)
    scene.add(sphere,mat,scale(.1)*translate(*pos))

camera.shoot()

