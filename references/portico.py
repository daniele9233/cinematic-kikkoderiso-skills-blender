"""Small external composition example. Supply this path as the first produce.py argument."""
from stage import Stage,props,plants
def compose(seed):
    scene=Stage(seed)
    scene.pave(half=5,start=-5,end=4,slab=True)
    scene.house('Residenza',-4,1.15,8,'#d7ad82','#385d5b',climb='rose')
    scene.add('Seduta',props.bench_wood_iron(seed,1.62),.65,.42)
    scene.add('Gatto',props.cat_sleeping(seed+2),.2,-.18)
    for i,x in enumerate((-1.03,-.57,1.93)):
        scene.pot(x,.38,.38+.065*i,plants.lavender(seed+i))
    return scene,('honey',(-1.22,-4.7,1.04),(.24,.73,1.02),41)
