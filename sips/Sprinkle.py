from ambrosia import *

def sprinkle(n,obj,grp):
    """Place, randomly, n objects in group (grp), randomly in the y=0 plane."""
    if n != 0:
        grp.add(obj,translate(rand(-100,100),0,rand(-100,100)))
        sprinkle(n-1,obj,grp)


ball = Sphere()
ball.material(redPlaster)
ball.scale(.05)

sprinkle(100,ball,scene)

camera.pos(xRot(30)).shoot()
                
