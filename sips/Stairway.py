from ambrosia import *

def place(n,obj,grp,init,delta):
    """Add n objects (obj) to a group (grp).  The first one is positioned
    with an initial transformation (init).  Each successive one is then
    placed using an additional transform (delta)."""
    if n > 0:
        grp.add(obj,init)
        place(n-1,obj,grp,init*delta,delta)

step = Cube().scale(.5,.03,.2).material(bluePlaster)

stairway = Group()
place(200,step,stairway,translate(50,0,0),translate(0,5,0)*yRot(18))

scene.add(stairway)
camera.shoot(scene)
