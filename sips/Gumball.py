# place gumballs in a sphere
from ambrosia import *

def plasterHue(h):
    """Construct a plaster material with hue h."""
    m = Material()
    m.type('plaster')
    m.color(hsv2rgb((h,1,1,)))
    return m

def gumball(n,obj,grp):
    """Place, randomly, n objects (obj) in group (grp), randomly in a hemisphere above the y=0 plane."""
    if n != 0:
        t = translate(rand(0,100),0,0)*zRot(rand(-90,90))*yRot(rand(0,360))
        grp.add(obj,t,plasterHue(rand(0,360)))
        gumball(n-1,obj,grp)


ball = Sphere()
ball.scale(.25)

environment.recursionLimit(10000)
machine = Group()
gumball(2000,ball,machine)
scene.add(machine)
camera.pos(xRot(0)).shoot()
                
