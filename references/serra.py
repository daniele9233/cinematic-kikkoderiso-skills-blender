"""An open-ended botanical gallery. No town or piazza scene is loaded."""
from stage import Stage, props, plants, Geo, hexc, tube, T
from olw.core import grid, box, lathe
import numpy as np


def compose(seed):
    scene = Stage(seed)
    scene.pave(half=7, start=-8, end=12, slab=True)
    steel = hexc('#35564b', .32)
    brass = hexc('#b49a65', .18)
    frame, glazing = Geo(), Geo()
    angles = np.linspace(0, np.pi, 49)
    arc = np.column_stack((2.72*np.cos(angles), np.zeros_like(angles), 2.45+1.54*np.sin(angles)))
    for y in np.linspace(-6, 6, 9):
        frame.merge(tube(arc, .055, 'IRON', steel, 12), T(0, y, 0))
        for sign in (-1, 1):
            x = sign*2.72
            column = lathe([(.155,0),(.155,.09),(.126,.11),(.121,.34),(.145,.36),(.142,.41),
                            (.085,.48),(.068,2.18),(.103,2.22),(.106,2.33),(.15,2.38),(.15,2.46)],
                           'IRON',steel,24)
            frame.merge(column,T(x,y,0))
            for z in (.42,2.29):
                frame.merge(lathe([(.11,z),(.116,z+.008),(.116,z+.024),(.11,z+.03)],'BRASS',brass,24),T(x,y,0))
            u = np.linspace(0,np.pi/2,14)
            brace = np.column_stack((sign*(2.08+.63*np.cos(u)),np.full_like(u,y),1.85+.80*np.sin(u)))
            frame.merge(tube(brace,.026,'IRON',steel,10))
    for x,_,z in arc[::4]:
        frame.merge(box(.047,12.12,.064,'IRON',steel,.006),T(x,0,z))
    for side in (-1,1):
        for z in (.22,.84,2.4):
            frame.merge(box(.075,12.1,.08,'IRON',steel,.007),T(side*2.72,0,z))
        for y in np.arange(-5.25,6,1.5):
            frame.merge(box(.034,.04,2.2,'IRON',steel,.004),T(side*2.72,y,1.32))
    # Thin single surfaces with their own UVs. The ends and lower sides stay open.
    for i in range(0,48,4):
        strip = np.stack((arc[i:i+5]+[0,-6,0],arc[i:i+5]+[0,6,0]),axis=1)
        glazing.merge(grid(strip,'GLASS',hexc('#e7f2eb'),uv='arc',flip=True))
    scene.add('Ghisa e ottone',frame)
    scene.add('Volta vetrata',glazing)
    scene.add('Panca',props.bench_wood_iron(seed,1.85),.2,3.54)
    scene.add('Annaffiatoio',props.watering_can(seed),1.18,2.92,0,-.55)
    scene.add('Gatto',props.cat_sleeping(seed+5),-.67,2.69)
    for i,y in enumerate((-3.,0.,3.)):
        scene.add('Opalina',props.hanging_lamp(seed+i,drop=.81,r=.17),0,y,3.97)
    for side in (-1,1):
        for i,y in enumerate(np.linspace(-4.6,5.6,12)):
            k=seed+39*(side+1)+i
            flower = (plants.fern(k,r=.56),plants.hydrangea(k,'#937da8'),plants.rosemary(k))[i%3]
            scene.pot(side*(2.04+scene.rng.uniform(-.18,.18)),y,.46+.10*(i%3),flower)
        for i,y in enumerate((-2,1.6,4.7)):
            scene.pot(side*3.48,y,.78,plants.lemon_tree(seed+i+8,2.8))
    for i,x in enumerate((-6,-3.7,-1.7,1.8,4,6)):
        scene.add('Giardino',plants.olive_tree(seed+9+i,5.2,.65),x,7.8+.65*(i%2))
    for i,x in enumerate((-5.7,-3.4,-.2,3.2,5.6)):
        scene.add('Cipresso',plants.cypress(seed+i,7+i%2,.6),x,10)
    for i,x in enumerate(np.linspace(-7,7,15)):
        scene.add('Oleandri',plants.oleander(seed+80+i,1.9+.32*np.sin(i*2),['#f5dcd5','#d78982'][i%2],.54),x,6.65+.21*(i%2))
    for side in (-1,1):
        for i in range(6):
            scene.add('Bordo verde',plants.oleander(seed+120+i,1.55,'#eed0bd',.46),side*5.2,i*1.35-1)
    return scene, ('honey',(-1.04,-4.12,1.18),(.14,2.68,1.79),29)
