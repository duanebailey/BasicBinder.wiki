from ambrosia import *

# these are constants: I want 5 points
n=5
# we'll actually use twice that many
n2=2*n
penta = polygon(n2)
outline = raisePoly(penta)
outline = scale(0.1).mapPoly(outline)
# push in dimples in decagon to form a star
for i in range(0,n2,2):
    outline[i] = scale(golden).mapPoint(outline[i])
outline = closePoly(outline)
outline = translate(50,0,0).mapPoly(outline)
bracelet = Spindle().profile(outline)

# Tin snips!
cutBracelet = Difference()
cutBracelet.add(bracelet,yellowPlastic)
cutBracelet.add(cube,translate(50,0,-50)*yRot(45),bluePlastic)

scene.add(cutBracelet)
camera.pos((0,50,-150)).shoot()
