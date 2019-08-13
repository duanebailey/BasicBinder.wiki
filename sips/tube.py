from ambrosia import *

# Build a uv-mapped cylinder given diameter, height, and u-circumference
# v-height and uvdia for the top.


def tube(d, h, uc, vh):
    """Build a cylinderical uv-patch mesh with diameter d, height h.
    The image u ranges from 0 to uc around the cylinder.
    The image v ranges from 0 to vh up-and-down."""

    # construction much like the semi-circular backdrop
    result = PatchMesh()
    # definition of a quarter-round:
    c = 0.552  # circular constant
    r = d/2
    h2 = h/2
    qc = [(-r, h2, 0), (-r, h2, c*r), (-c*r, h2, r), (0, h2, r),
          (-r, h2, 0), (-r, h2, c*r), (-c*r, h2, r), (0, h2, r),
          (-r, -h2, 0), (-r, -h2, c*r), (-c*r, -h2, r), (0, -h2, r),
          (-r, -h2, 0), (-r, -h2, c*r), (-c*r, -h2, r), (0, -h2, r)]
    uc4 = uc/4
    for i in range(4):
        quv = [[i*uc4, vh], [(i+1)*uc4, vh], [(i+1)*uc4, 0], [i*uc4, 0]]
        result.addUVPatch(yRot(i*90)(qc), quv)
    result.refinement(5)
    return result


cow = Material().surfaceImage('purpleCow')
scene.add(bulb, translate(0, 300, 0))
scene.add(tube(100, 100, 1, 1), yRot(180), cow)
camera.pos((0, 200, -200))
camera.shoot()
