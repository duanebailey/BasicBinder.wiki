# Experimentation with morphing
from ambrosia import *

# Add 50 small balls to the scene
#                                  pos    hue  transparency
for (pos,hue,tsp) in morph(50,((-200,0,0), 0,   0), 
                              ((0,200,0),    180, 0),
                              ((200,0,0), 360,  1)):

    mat = Material()
    mat.color(hsv2rgb((hue,1,1)))
    mat.transparency(tsp)
    mat.refraction(1.5)
    mat.reflection(0.2)
    mat.diffuse(.8)
    
    scene.add(sphere,mat,scale(.1)*translate(*pos))

camera.shoot()

