# Duane's efforts from February 18, 2014 (Lecture 4):
from ambrosia import *

### Stonework for a building:
# These variables determine the characteristics of the trim.
toolRadius = 50
beadRadius = 10
beadInset = 2
edge = 10 # thickness of trim/molding edge
length = 300 # length of trim

# This is the tool construction:
# It's a cylinder with bead/piping removed.
tool = Difference()
tool.add(cylinder,xRot(-90)*scale(toolRadius/50,toolRadius/50,1))
tool.add(cylinder,xRot(-90)*scale(beadRadius/50,beadRadius/50,1.1)*translate(toolRadius-beadRadius+beadInset,0,0)*zRot(-45))

# Color of my sandstone, yellow, with red tinge:
sandstone = Material()
sandstone.type('plaster')
# Color thinking: yellow is (1,1,0)
# Light yellow is weighted average of yellow and white ~ (1,1,.8)
# Sandstone has more red than other colors: (1,.9,.7)
sandstone.color( (1,.9,.7) )

# The ultimate trim:
trim = Difference()
trim.add( cube, sandstone, translate(-50,50,0)*scale(.6,.6,1))
# use tool to remove much of the body
trim.add( tool, scale(1,1,1.1)*translate(-50-edge,edge+50,0))

scene.add(trim,scale(1,1,length/100))
camera.pos(xRot(15)).shoot()
