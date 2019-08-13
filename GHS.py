from ambrosia import *

woodMat = Material().surfaceImage("oak.png").specularity(0.6).ambient(0.4)
# Build a oak box:
oakBox = Mesh()
uvUnit = [[0,0],[0,1],[1,1],[1,0]]
oakBox.addUVPoly([(-250,-100,-250),(-250,-75,250),(250,-75,250),(250,-100,-250)],uvUnit)
oakBox.addUVPoly([(-250,-75,250),(-250,400,250),(250,400,250),(250,-75,250)],uvUnit)
oakBox.addUVPoly([(250,-75,250),(250,400,250),(250,375,-250),(250,-100,-250)],uvUnit)
oakBox.addUVPoly([(-250,-75,250),(-250,400,250),(-250,375,-250),(-250,-100,-250)],uvUnit)
oakBox.material(woodMat)
# 
t1 = Torus().major(45).minor(5)
t2 = Difference().add(t1,xRot(90)).add(cube,translate(-50,50,0).zRot(-45))
circ = Group()
circ.add(t2,translate(0,45,0))
circ.add(sphere,scale(.1)*translate(-45,0,0)*zRot(-45)*translate(0,45,0))
circ.add(sphere,scale(.1)*translate(-45,0,0)*zRot(-135)*translate(0,45,0))

def GHS(n,obj):
    if n == 1:
        return obj
    else:
        sGHS = GHS(n-1,obj)
        g = Group()
        g.add(obj)
        g.add(sGHS,zRot(90)*scale(.55)*translate(45/(2**0.5),45+(45/(2**.5)),0))
        g.add(sGHS,zRot(-90)*xRot(90)*scale(.55)*translate(-45/(2**0.5),45+(45/(2**.5)),0))
        return g

collection = GHS(4,circ)

goldMat = Material().color((1,.88,.64)).ambient(.2).diffuse(.7).roughness(.1).reflection(.5).specularity(.4)

image.background(white).antiAlias(1)

scene.add(oakBox).add(collection,goldMat,scale(2)*xRot(-30)*translate(0,-80,-50))
camera.shoot(scene)
