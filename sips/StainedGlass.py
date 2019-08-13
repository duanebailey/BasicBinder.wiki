# Duane's window
from ambrosia import *
__all__ = ['baileyWindow']

# A bright yellow glass material
yellowGlass = Material()
yellowGlass.color( (1,1,0, 0.3 ) ) # 0.3: 30% of light is unfiltered, 70% yellow
yellowGlass.transparency(.7)
yellowGlass.refraction(1.5)        # important
yellowGlass.diffuse(.8)
yellowGlass.reflection(0.1)

blueGlass = Material()
blueGlass.color( (0,0,1, 0.3 ) )
blueGlass.transparency(.7)
blueGlass.refraction(1.5)
blueGlass.diffuse(.8)
blueGlass.reflection(0.1)

# construct our friend, the Sun
pane1 = Prism()
#  a yellow cutout in the upper right of a 100x100 window
pane1Outline2d = [(65,100), (65,75), (75,65), (100,65),
                  (100,65), (100,65), (100, 100), (100,100),
                  (100,100), (100,100), (65,100), (65,100)]
pane1Outline = raisePoly(pane1Outline2d)
pane1.profile(pane1Outline)
pane1.bezier()
pane1.scale(1,1,0.05)
pane1.material(yellowGlass)

# Blue, elsewhere
pane2 = Prism()
# notice we re-use the outline from the beginning of the sun.
pane2Outline2d = pane1Outline2d[0:4]+[(100,65),(100,65),(100,0),(100,0),
                                      (100,0),(100,0),(0,0),(0,0),
                                      (0,0),(0,0),(0,100),(0,100),
                                      (0,100),(0,100),(65,100),(65,100)]
# (if we needed to, we could reverse the outline found in pane1 with:
#  pain1Outline2d[3:-1:-1] - start at 3rd point, go down to (but not) -1,
#                            moving back one point at a time
#  or: pain1Outline2d[:4][::-1] - reverse the first four points)
pane2.profile(pane2Outline2d)
pane2.bezier()
pane2.scale(1,1,0.05)
pane2.material(blueGlass)

baileyWindow = Group()
baileyWindow.add(pane1)
baileyWindow.add(pane2)


# this if statement identifies when we're running stainedGlass as a script
if __name__ == '__main__':
    backdrop = Plane()
    backdrop.material(whitePlaster)
    backdrop.xRot(-90).translate(0,0,600)

    # re-group to allow better control of lights
    scene = Group()
    scene.add(backdrop)
    scene.add(baileyWindow)
    scene.add(bulb,translate(0,300,0))
    scene.add(bulb,translate(0,100,-500))

    camera.pos(yRot(30)).angle(40).shoot(scene)


    
