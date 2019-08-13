# A Cookbook of Ambrosia Models

Here we present a number of models.

## A Simple Model

[`Princess.py`](sips/Princess.py)  
In one class we started with a snowman, but she turned out to be a princess.
This model demonstrates the relationship between the different kinds of transformations (`scale`, `translate`, and `rotate`).  Note that the order of the transformations is important; swapping adjacent transformations
typically changes the effect.  Note, also, that the author has taken ownership of the model
with a copyright statement.

[ [[/images/princess.png|princess.png]] ](images/princess.png)  


[`TinkerToy14.py`](sips/TinkerToy14.py)  
This is our friend Mort. He's suffered some serious injury over the years. Here, for example, he has no head:

[ [[/images/tinkertoy14.png|tinkertoy14.png]] ](images/tinkertoy14.png)  


CSG Models
---
[`Rattle16.py`](sips/Rattle16.py)  
A baby's rattle: a pair of cages with teapots inside (2016).

[ [[/images/rattle.png|rattle.png]] ](images/rattle.png)  


[`GoStoneF14.py`](sips/GoStoneF14.py)  
A model constructed by the intersection of two spheres and a cylinder (2014).

[ [[/images/gostonef14.png|gostonef14.png]] ](images/gostonef14.png)  


[`Constant16.py`](sips/Constant16.py)  
A window frame of constant diameter.

[ [[/images/constant16.png|constant16.png]] ](images/constant16.png)  


Meshes
---
[`box16.py`](sips/box16.py)  
A simple cube constructed using a mesh. 

The cube is constructed by specifying the polygon that represents the front face, and then using the front as the model for the other five, each added to a mesh. When the mesh encloses area, it becomes solid.

We experimented with subtracting a sphere from the top, right, front corner. If you pull the front face slightly too forward (eg. translate(0,0,-60) ), the result is a collection of squares, not a solid.

[ [[/images/box16.png|box16.png]] ](images/box16.png)  


[`wowmirror16.py`](sips/wowmirror16.py)  
A stage composed of three mirrors. When Mort looks into any pair of mirrors he sees a right image. When all three mirrors are used, any light ray emitted reflects directly back to the source (see [this](https://en.wikipedia.org/wiki/Corner_reflector) Wikipedia article).

[ [[/images/wowmirror16.png|wowmirror16.png]] ](images/wowmirror16.png)  


[`cubie16.py`](sips/cubie16.py)  
A cube-mesh that is extruded.

[ [[/images/cubie16.png|cubie16.png]] ](images/cubie16.png)  


[`pot16.py`](sips/pot16.py)  
A flower pot/mesh that is the result of a sweep.

[ [[/images/pot16.png|pot16.png]] ](images/pot16.png)  


Material Properties
---
[`chalk-color.py`](sips/chalk-color.py)  
Colored chalk, spanning the hues.

[ [[/images/chalk-color.png|chalk-color.png]] ](images/chalk-color.png)  


[`chalk-diffuse.py`](sips/chalk-diffuse.py)  
Blue chalk, with diffuse varying from 0.05 (left) to 1 (right).

**Warning:** Diffuse level 0 is not working; use 0.05 

[ [[/images/chalk-diffuse.png|chalk-diffuse.png]] ](images/chalk-diffuse.png)  


[`chalk-reflection.py`](sips/chalk-reflection.py)  
Blue chalk, with reflection varying from 0 (left) to 1 (right).  

[ [[/images/chalk-reflection.png|chalk-reflection.png]] ](images/chalk-reflection.png)  


[`chalk-transparency.py`](sips/chalk-transparency.py)  
Blue chalk, with transparency varying from 0 (left) to 1 (right).  

[ [[/images/chalk-transparency.png|chalk-transparency.png]] ](images/chalk-transparency.png)  


[`balls-refraction.py`](sips/balls-refraction.py)  
Transparent (level 0.5) blue spheres, with refraction varying from 1 (left) to 2.5 (right).  

[ [[/images/balls-refraction.png|balls-refraction.png]] ](images/balls-refraction.png)  


[`chalk-specularity.py`](sips/chalk-specularity.py)  
Reflective blue chalk, with specularity varying from 0 (left) to 1 (right).  

[ [[/images/chalk-specularity.png|chalk-specularity.png]] ](images/chalk-specularity.png)  


UVMapping
---
[`wallofcows16.py`](sips/wallofcows16.py)  
An example of mapping an image onto a single polygon.  

Source Image:  
[ [[/images/purplecow.png|purplecow.png]] ](images/purplecow.png)  

Resulting Image (A wall of six cows):    
[ [[/images/wallofcows.png|wallofcows.png]] ](images/wallofcows.png)  


[`cowPosterboard.py`](sips/cowPosterboard.py)  
Here, a single image, mapped across three sections of a poster.

A purple cow science fair poster.  
[ [[/images/cowposterboard.png|cowposterboard.png]] ](images/cowposterboard.png)  


Lights and Spotlights
---
[`cowLights.py`](sips/cowLights.py)  
A cow with two lights.

A cow and two lights: yellow on left, purple on right.  
[ [[/images/cowlights.png|cowlights.png]] ](images/cowLights.png)  


[`cowSpots.py`](sips/cowSpots.py)  
Soft and hard spots on a cow.

A cow and two spotlights: soft yellow on left, hard purple on right.  
[ [[/images/cowspots.png|cowspots.png]] ](images/cowspots.png)  


Groups of Non-overlapping Objects
---
[`pencils.py`](sips/pencils.py)  
Adding pencils of various diameters into a 30x100x100 pencil case.

Variable sized pencils (rods) placed in a constrained area.  
[ [[/images/pencilcase.png|pencilcase.png]] ](images/pencilcase.png)  


Semicircular Backdrop
---
[`pano.py`](sips/pano.py)  
Here, we took a panoramic image from an iPhone and mapped it onto a semicircular backdrop. The photo used for the backdrop is to the right. We constructed a movie that allows the camera to spin around, slightly offset from the origin, to view it's environment. The result is the movie found [here](./animations/ClassMovie.mp4) 

[Katie Leinbach](https://csdoc.cs.williams.edu/ambrosia/index.php/Katie_Leinbach) has successfully used this to place uv-mapped labels on champagne bottles: simply change the Z coordinates of the screen to be negative and the screen becomes a label that bows out.

Panorama of the class:  
[ [[/images/class.png|class.png]] ](images/class.png)  


Building UV-mapped Cubes
---
[`bricks.py`](sips/bricks.py)  
It is common to want to uv-map cubes in a consistent manner with wallpaper, brick patterns, etc. This model defines a new function, bricks, that constructs a rectangular parallelepiped (a stretched cube) about the origin. We give the physical dimensions of the cube. In addition, we give the span of UV coordinates across the width, height, and depth of the cube. The process is simply one of constructing a Mesh with carefully constructed uv-mapping.

The image, here, is a wall with width 80 (uv-span of 8), height 20 (uv-span of 2), and depth 10 (uv-span of 1). Note that it is best to start with a square image for surface mapping and that relative dimensions are the same physically and in uv-space.

A cow-barrier:  
[ [[/images/cowwall.png|cowwall.png]] ](images/cowwall.png)  


[`tube.py`](sips/tube.py)  
Here, a uv-mapped tube - a hollow uv-mapped PatchMesh, shaped like cylinder, but hollow.  

This is constructed from a four-patch mesh. You must specify the diameter and height, and the range of u values around the tube along with the range of v up the tube.  

A cow straw.  
[ [[/images/tube.png|tube.png]] ](images/tube.png)  


A Sweep with Bezier Outline
---
[`cup.py`](sips/cup.py)  
Here, we construct a Bezier surface that appears to be swept, when viewed from above. In the image below, the cup has 5 sides, each of which is shaped by a spline.  

The approach is to, when seen from above, construct a single pie-slice of the cup. We accomplish this, here, with a Bezier-profiled prism, most of which is carved away by two cubes. Once the pie-wedge is constructed, we can place n (here, 5) of these about the y-axis, through rotation.  

[Emily Krueger](https://csdoc.cs.williams.edu/ambrosia/index.php/Emily_Krueger) is probably using this to describe the shape of rocks on a jetty.  

A rose cup.  
[ [[/images/cup.png|cup.png]] ](images/cup.png)  


Placing Stones Along a Path
---
[`stonePath.py`](sips/stonePath.py)  
One example of placing objects: placing stones along a path.

Segment of a stone path:  
[ [[/images/stonepath.png|stonepath.png]] ](images/stonepath.png)  


HeightFields
---
[`Coin.py`](sips/Coin.py)  
Constructing a coin from Lincoln's image. This is a simple model making use of a 'HeightField'. The HeightField is a mesh that fits within the standard 100x100x100 box, constructed from an image. The dark parts of the image are at y=0, while the white pixels correspond to the highest points. The image can be smoothed and clipped to construct meshes of a wide variety of shapes and profiles.

Original Image:  
[ [[/images/lincoln.png|lincoln.png]] ](images/lincoln.png)  

Resulting Image:  
[ [[/images/coinf14.png|coinf14.png]] ](images/coinf14.png)  


Complex Models
---
[`Lamp.py`](sips/Lamp.py)  
Building a Tiffany-style lamp that casts a checkerboard pattern on the ceiling.

[ [[/images/lamp.png|lamp.png]] ](images/lamp.png)  




# 2014 Models

[`Snowman.py`](sips/Princess.py)  
This was the culmination of our first experiment with modeling during the first week of class.

Things to note:
* The model includes a comment with author's name.
* There is only one snowman head, but the carrot can be colored differently as you add multiple heads (see code).

[ [[/images/snowman.png|snowman.png]] ](images/snowman.png)  


Constrained Solid Geometry (CSG) Models
---  
[`GoStone.py`](sips/GoStone.py)  
This is our experiment to create a Go stone. It makes use of an Intersection to generate a 75x40 object centered at the origin. I've added two: one one and one black. These materials could be greatly improved.

[ [[/images/gostone.png|gostone.png]] ](images/gostone.png)  


[`StoneTrim.py`](sips/StoneTrim.py)  
Our experiment with complex CSG primitives. We construct
a cutting tool (using a Difference) that is used to carve shapes in another solid (here, a cube).

[ [[/images/stonetrim.png|stonetrim.png]] ](images/stonetrim.png)  


Mesh Construction
---
[`Cube1.py`](sips/Cube1.py)  
We constructed a Mesh-based cube from individual faces.

[ [[/images/cube1.png|cube1.png]] ](images/cube1.png)  


[`Cube2.py`](sips/Cube2.py)  
This generates the same model as above, but the cube is extruded by providing the front face and a transformation that takes us to the back face.


[`Cube3.py`](sips/Cube3.py)  
This generates a cube, but the final result is rotated 45 degrees about the y-axis. It uses sweep!

[ [[/images/cube3.png|cube3.png]] ](images/cube3.png)  


[`Planter1.py`](sips/Planter1.py)  
This is a swept redwood planter, with 7 sides. Notice the bottom has a 7-sided drain hole because the profile does not meet the y-axis. Swept objects are always solid.

[ [[/images/planter1.png|planter1.png]] ](images/planter1.png)  

The second model is the same as first, but the number of steps is 30, and not 7, and the profile makes contact with the y axis. This object is solid. We could, if we wanted, extrude a 7 sided drill bit and drill a 7-sided hole in the bottom for drainage.  

[ [[/images/planter2.png|planter2.png]] ](images/planter2.png)  

Below, we see the cross sections of the planter-with-hole (top) and the planter without hole (bottom).

[ [[/images/plantercross.png|plantercross.png]] ](images/plantercross.png)  


[`StarBracelet.py`](sips/StarBracelet.py)  
Here, we construct a swept bracelet with a star as its cross-section. To form the star easily, we construct a decagon, and then scale in every other point. This profile is then offset from the origin, and swept. I've used a cube, rotated as a wedge, colored blue, to act as snips to reveal the profile.

[ [[/images/starbracelet.png|starbracelet.png]] ](images/starbracelet.png)  


[`Cube4.py`](sips/Cube4.py)  
We re-visit the well worn task of constructing a cube. This time we construct it using polygon profile for a Prism. The polygon assures one point of the profile is on the +x axis. The diameter is 100, so we scale it up by the square root of 2 to get edges of length 100. Prisms always have depth 100, are oriented along the z-axis, and contain the origin.

[ [[/images/cube4.png|cube4.png]] ](images/cube4.png)  

Below is an image of a star prism made using the same method.

[ [[/images/starprism.png|starprism.png]] ](images/starprism.png)  


[`Planter4.py`](sips/Planter4.py)  
Here's a perfectly smooth flower pot, with no drain hole. It is the result of constructing a Spindle whose profile is similar to those above.

[ [[/images/planter4.png|planter4.png]] ](images/planter4.png)  


[`StarBangle.py`](sips/StarBangle.py)  
Finally, the star bracelet, realized as a profile to a Spindle.

[ [[/images/starbangle.png|starbangle.png]] ](images/starbangle.png)  


Material Design
---
[`Materials.py`](sips/Materials.py)  
An example developing a "tribe" of different spherical objects in different materials. This example demonstrates the use of the "for loop", which takes a "range" of values. The general format for range is range(start, stop, step), where start is the first value considered, the loop stops as soon as the value is greater or equal to stop, and each value is step more than the previous value.  

The for loop, here, ranges across a variety of angles that determine the rotation of the sphere around the scene's center. In the attached code you we model different hues of solid pastel material, but you can use the loop to determine different levels of transparency, etc.

[ [[/images/materials.png|materials.png]] ](images/materials.png)  


[`GlassCone.py`](sips/GlassCone.py)  
Here, we developed a green glass cone. It's been raised a littlebit to expose a blue sphere behind, to give a hint of refraction.

[ [[/images/glasscone.png|glasscone.png]] ](images/glasscone.png)  


[`Urn.py`](sips/Urn.py)  
Our first model of a Bezier-based spindle: an urn.

[ [[/images/urn.png|urn.png]] ](images/urn.png)  


[`Loaf.py`](sips/Loaf.py)  
Our first model of a Bezier-based prism: a bread loaf.

[ [[/images/loaf.png|loaf.png]] ](images/loaf.png)  


Glass Materials and Bezier Curves
---
[`StainedGlass.py`](sips/StainedGlass.py)  
A model we developed in class. This is a stained glass window of a blue sky with a sun in the upper right. The class version used a spot light; here we opt for careful placement of standard bulbs.

[ [[/images/stainedglass.png|stainedglass.png]] ](images/stainedglass.png)  


Programmed Replication
---
[`Sprinkle.py`](sips/Sprinkle.py)  
We saw how to "sprinkle" n copies of an object in a plane. If n is zero, nothing need be done. Otherwise, the definition simply takes an object (ideally designed at the origin) and randomly translates it in the x and z directions. It then simply sprinkles n-1 other objects. With only a few changes each object could be placed using a different (perhaps random) material, or rotated randomly.

[ [[/images/sprinkle.png|sprinkle.png]] ](images/sprinkle.png)  

If you're following the lead of Blakeleigh Chaney and placing playing cards on the table, it's ok if they overlap, but they should appear to be on top of one another. This can be done by giving each card a slightly different elevation, based, say, on it's card number.  


[`Gumball.py`](sips/Gumball.py)  
Here, we construct the contents of a gumball machine. We're not too worried about whether the gumballs overlap. Each ball is constructed at the origin, with its own material, pushed randomly to the right, rotated around the z axis above or below the plane on the right, and then finally rotated, using a y-rotation to some longitude between 0 and 360.

[ [[/images/gumball.png|gumball.png]] ](images/gumball.png)  


[`Stairway.py`](sips/Stairway.py)  
Here, use of a general placement function. We construct a spiral staircase by adding multiple steps. The first step is placed to the right of the origin; remaining steps are placed relative to the last one. Essentially, the transformation needed for the second step is simply the transformation for the first, followed by a lift and a y-rotation.

[ [[/images/stairway.png|stairway.png]] ](images/stairway.png)  


Blend and Morph
---
[`Morph1.py`](sips/Morph1.py)  
This was our first graphical experiment with using morph to generate different positions, p. It generated the image of 10 balls, all in a row:

[ [[/images/morph1.png|morph1.png]] ](images/morph1.png)  


[`Morph2.py`](sips/Morph2.py)  
Placing balls according to a more complex quadratic morph. Here, each component of the morph specifies not only position, but color and transparency. The ball moves from the left to the right, heading upward:

[ [[/images/morph2.png|morph2.png]] ](images/morph2.png)  


[`Morph3.py`](sips/Morph3.py)  
Here, we don't directly specify the y coordinate, but we specify an angle (in radians) that we use to compute a sine wave.

[ [[/images/morph3.png|morph3.png]] ](images/morph3.png)  


Animation
---
**Be aware: you need to create a folder, called animations, to run these examples.**  

[`BallDrop.py`](sips/BallDrop.py)  
Making a 5-frame movie from five stills. Ball drops from 100 to 0.  

[Ball drop, the movie.](./animations/BallDrop.mp4)  


[`BallDrop2.py`](sips/BallDrop2.py)  
A small animation, 30 frames, that simulates a bouncing ball. The model has several features: (1) it uses a placement function that sets the absolute transformation associated with the ball reference and (2) it uses the .film method of the camera that uses the placement function, parameterized by morphed parameters to adjust the model between frames.    

[A bouncing ball.](./animations/BallDrop2.mp4)  


Miscellany
---
[`LincolnCoin.py`](sips/LincolnCoin.py)  
We use a HeightField to construct a mesh that we place on the surface of the coin. See Lecture 17 for details on HeightField use.  

Source Image:

[ [[/images/lincoln.png|lincoln.png]] ](images/lincoln.png)  

The Result:

[ [[/images/lincolncoin14.png|lincolncoin14.png]] ](images/lincolncoin14.png)  


[`Sculpt.py`](sips/Sculpt.py)  
We use the loft function to cast a mesh over a series of cross sections, after a sculpture by Helaman Fergeson.

[ [[/images/sculpt.png|sculpt.png]] ](images/sculpt.png)  

We also discussed polyhedra. Ambrosia includes Hexahedron (same as Cube), Tetrahedron, Octahedron, Dodecahedron, Icosahedron. Typically, we use something like this:  

```python
d = Dodecahedron()
scene.add(d,whitePlaster)
```


[`Collide.py`](sips/Collide.py)  
A model that keeps track of the positions of objects to avoid overlap. Each object carries its own position as an attribute. You set attributes with .set(name,value), and get them with .get(name). The result returned is the value last set.

We'd like to place a number of spheres within a radius of the origin, at y=0. When we construct a sphere and place it randomly, we first check to see if some existing sphere is already within one diameter of the desired location; if so: try again.

[ [[/images/collide.png|collide.png]] ](images/collide.png)  


[`Tree.py`](sips/Tree.py)  
A model that simulates a tree. This one appears to be an apple tree, but others are possible by changing the angles that branches make with the trunk.

[ [[/images/tree.png|tree.png]] ](images/tree.png)  


[`MappedCube.py`](sips/MappedCube.py)  
A uv-mapped cube. When you call mappedCube you specify the number of repeats of a surface image along the x, y, and z dimensions, independently. They may be fractional values.

[ [[/images/mappedcube.png|mappedcube.png]] ](images/mappedcube.png)  
