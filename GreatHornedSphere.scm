;Kathryn Lindey (c) 2007
;A golden great horned sphere in a wooden box.  I made the two "prongs" interweave because it looks cooler that way.  The topology is unchanged by this -- it is still a "sphere" -- I just made the prongs a little bigger. 

(require (lib "Defs.ss" "Mead"))
(tell environment (imageFolder "Lindsey Lab 8"))

;the material of the wood box
(object woodMat Material
        (surfaceImage "oak.png")
        )

(tell woodMat (specularity .6)(ambient .4))

;the box the horned sphere sits in 
(object oakBox Mesh
        (addUVPoly '((-250 -100 -250)(-250 -75 250)(250 -75 250)(250 -100 -250))'((0 0)(0 1)(1 1)(1 0)))
        (addUVPoly '((-250 -75 250)(-250 400 250)(250 400 250)(250 -75 250))'((0 0)(0 1)(1 1)(1 0)))
        (addUVPoly '((250 -75 250)(250 400 250)(250 375 -250)(250 -100 -250))'((0 0)(0 1)(1 1)(1 0)))
        (addUVPoly '((-250 -75 250)(-250 400 250)(-250 375 -250)(-250 -100 -250))'((0 0)(0 1)(1 1)(1 0)))
        (material woodMat)
        )

;circ is the object that is the great horned sphere with one iteration.  t1 and t2 help to create circ.
(object t1 Torus
        (major 45)
        (minor 5)
        )
(object t2 Difference
        (add t1 (xRot 90))
        (add cube (xform (translate -50 50 0)(zRot -45)))
        )
(object circ Group
        (add t2 (translate 0 45 0))
        (add sphere (xform (scale .1 .1 .1)(translate -45 0 0)(zRot -45)(translate 0 45 0)))
        (add sphere (xform (scale .1 .1 .1)(translate -45 0 0)(zRot -135)(translate 0 45 0)))
        )

;the program that makes the Great Horned Sphere
(define (GHS n obj)
  (if (= n 1) obj 
      (begin
        (let* ([sGHS (GHS (- n 1) obj)]
               [g (new Group)])
          (tell g 
                (add obj)
                (add sGHS
                     (compose
                      (zRot 90)
                      (scale .55 .55 .55)
                      (translate (/ 45 (sqrt 2)) (+ 45 (/ 45 (sqrt 2))) 0)
                      )
                     )
                (add sGHS
                     (compose
                      (zRot -90)
                      (xRot 90)
                      (scale .55 .55 .55)
                      (translate (/ -45 (sqrt 2)) (+ 45 (/ 45 (sqrt 2))) 0))
                     )
                )
          g
          )
        )
      )
  )
 

;we make the horned sphere with 9 iterations
(define collection (GHS 9 circ))

;the gold materials
(object goldMat Material
        (color '(1 .88 .65))
        (ambient .2)
        (diffuse .7)
        (roughness .1)
        (reflection .5)
        (specularity .4)
        )
        

(tell image
      (background white)
      (width 1440)
      (antiAlias 1)
      )

(tell scene
      (add oakBox)
      (add collection goldMat (xform (scale 2 2 2)(xRot -30)(translate 0 -80 -50)))
      )

(tell camera
      (shoot)
      )

         



            