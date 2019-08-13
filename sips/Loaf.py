from ambrosia import *

profile2d = [ (25,0), (25,0), (25,50), (25,50), # a line from 25,0 to 25,50
              (25,50), (75,50), (50, 100), (0, 100), # right lobe of loaf
              (0, 100), (-75,100), (-50, 40), (-25,50), # left lobe of loaf
              (-25, 50), (-25,50), (-25,0), (-25,0), # left side
              (-25,0), (-25, 0), (25, 0), (25, 0) ] # bottom of loaf

profile3d = raisePoly(profile2d)

wonder = Prism()
wonder.profile(profile3d)
wonder.bezier()

scene.add(wonder,scale(1,1,2),whitePlaster)

camera.pos(translate(100,200,0))
camera.shoot()
