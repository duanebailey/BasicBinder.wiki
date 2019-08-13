from ambrosia import *

gold = Material().color(yellow)
gold.transparency(0).specularity(.8).reflection(.2).diffuse(.8)

abe = HeightField()
abe.image("Lincoln.png")
abe.smooth(True)
abe.clipLevel(0.001)
abe.translate(0, 50, 0).scale(.75, .05, .75)

coin = Group()
coin.add(cylinder, scale(1, .1, 1))
coin.add(abe, translate(0, 5, 0))
scene.add(coin, scale(3), gold)
camera.pos(xRot(45)).shoot(scene)
