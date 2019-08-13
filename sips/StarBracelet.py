from ambrosia import *

# these are constants: I want 5 points
n=5
# we'll actually use twice that many
n2=2*n
penta = polygon(n2)
outline = raisePoly(penta)
outline = scale(0.1).mapPoly(outline)
# the following is a loop that selectively scales the
# even points inward by (drum roll) the golden ratio
for i in range(0,n2,2):
    outline[i] = scale(golden).mapPoint(outline[i])
outline = translate(50,0,0).mapPoly(outline)
bracelet = sweep(outline,30)

# Bring out the tin snips!
cutBracelet = Difference()
cutBracelet.add(bracelet,yellowPlastic)
cutBracelet.add(cube,translate(50,0,-50)*yRot(45),bluePlastic)

scene.add(cutBracelet)
camera.pos((0,50,-150)).shoot()
