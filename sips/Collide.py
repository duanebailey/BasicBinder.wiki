# place several spheres in scene, without overlap
# if this program takes a long time, it may be because it's impossible
# to pack that many objects within the constraints.  Beware.
from ambrosia import *

# spheres in the scene: initially, none
team = []
# how many have been added?  spheres
spheres = 0
while spheres < 100:
   # These balls are spheres, diameter 10.  all yellow
   s = Sphere().scale(.1).material(yellowPlaster)

   # distribute within a circle, radius 150
   a = rand(0, 360)
   r = rand(0, 150)

   # this transformation will place the sphere in a random location
   t = translate(r, 0, 0)*yRot(a)

   # this point is where the center of the sphere is
   pos = t((0, 0, 0))

   # have there been collisions? not yet
   collide = False

   # check all the spheres of the scene for overlap
   for member in team:
       # get the 'attribute' called 'position' (we add it, below)
       memberPos = member.get('position')

       # if the position is close to pos, we need to re-pick position
       if distance(pos, memberPos) < 10:
           collide = True

   # if no collision had been detected, add the sphere to the scene
   # and to list of spheres
   if not collide:
       # set the attribute, position
       s.set('position', pos)
       # add it to the scene using transformation t
       scene.add(s, t)
       # add it to the list of team members
       team.append(s)
       # one more sphere: done
       spheres = spheres+1

# lift camera
camera.pos(xRot(30))
# shoot image
camera.shoot()
