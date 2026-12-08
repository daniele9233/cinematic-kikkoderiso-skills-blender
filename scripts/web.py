import sys,os,math,bpy
from pathlib import Path
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).parent))
from stage import Stage,props,view,presets
from recipe import resolve,output
from olw.core import *
from olw import bake as BK,export as EX
if not bpy.app.background: raise RuntimeError('Run in background only')
id,folder,mode,*opts=sys.argv[sys.argv.index('--')+1:]
if mode not in ('test','draft','full'):raise ValueError((id,mode))
OUT=output(folder)
view.reset()
if id=='bistro':
    s=Stage();s.table(0,0,2);s.add('Lamp',props.lamp_post(5),1.2,.3)
else:id,s,_=resolve(id,next((int(v) for v in opts if v.isdigit()),17))
g=Geo()
for _,piece in s.parts:g.merge(piece)
V,F,UV,M,Tn=g.arrays()
lights=s.lights
if 'sphere' in opts:
    V=bend(V,90.)
    lights=[dict(l,pos=tuple(bend(np.array([l['pos']]),90.)[0])) for l in lights]
log=print
SUN=unit(np.array([-.82,-.36,.455]))
TRANS = ('GLASS', 'WATER', 'LAMP', 'POOL'); op = ~np.isin(M.astype(str), TRANS); log('stage; opaque faces', int(op.sum()), 'lights', len(lights))
# per-vertex albedo: tint (linear); textured non-neutral materials multiply by their mean colour
alb = s2l(Tn[:, :3]).copy()
for k, c in BK.MEAN.items():
    f = M == k
    if f.any(): vid = np.unique(F[f][F[f] >= 0]); alb[vid] *= np.array(c)
def sub(mask):
    f = F[mask]; u = np.unique(f[f >= 0]); lut = -np.ones(len(V), np.int64); lut[u] = np.arange(len(u)); return u, np.where(f >= 0, lut[np.maximum(f, 0)], -1)
u, Fo = sub(op); ob = BK.make_mesh('static', V[u], Fo, alb[u]); log('mesh', len(u), 'verts')
spp={'test':(4,4,6,8),'draft':(48,32,64,96),'full':(256,160,384,512)}[mode]
res=BK.bake_scene({'static':ob},[],SUN,lights,spp)
md = ob.modifiers.new('wn', 'WEIGHTED_NORMAL'); md.mode = 'FACE_AREA'; md.keep_sharp = True; md.weight = 60; dg = bpy.context.evaluated_depsgraph_get(); ev = ob.evaluated_get(dg).to_mesh(); N = np.empty(len(ev.loops) * 3, np.float32); ev.corner_normals.foreach_get('vector', N); N = N.reshape(-1, 3); log('normals', len(N))
bs = {k: np.asarray(v, np.float32) for k, v in res['static'].items()}
# denoise: average the baked values of coincident corners with similar normals, then one smoothing pass along faces
vo, To, fo, mo = EX.corners(Fo); nc = len(vo)
def smooth(a, it=1):
    q = np.round(N * 3).astype(np.int64); h = vo * 1000003 + (q[:, 0] + 4) * 10007 + (q[:, 1] + 4) * 101 + (q[:, 2] + 4); _, inv = np.unique(h, return_inverse=True); cnt = np.bincount(inv).astype(np.float32)
    for _ in range(it):
        m = np.stack([np.bincount(inv, a[:, i]) / cnt for i in range(a.shape[1])], 1)[inv]; st = np.r_[0, np.cumsum(np.where(Fo[:, 3] < 0, 3, 4))[:-1]]; fs = np.add.reduceat(m, st, 0) / np.where(Fo[:, 3] < 0, 3, 4)[:, None]; fi = np.repeat(np.arange(len(Fo)), np.where(Fo[:, 3] < 0, 3, 4)); m2 = fs[fi]; a = np.stack([np.bincount(inv, m2[:, i]) / cnt for i in range(a.shape[1])], 1)[inv] * .5 + m * .5
    return a.astype(np.float32)
# covered corners: something solid right in front of them (sills, plinths, frames, steps). Cycles bakes them black and the
# black would bleed by interpolation onto the visible faces: replace them with the values of their uncovered neighbours.
from mathutils.bvhtree import BVHTree
from mathutils import Vector
qn = np.round(N * 3).astype(np.int64); hk = vo * 1000003 + (qn[:, 0] + 4) * 10007 + (qn[:, 1] + 4) * 101 + (qn[:, 2] + 4); _, rep, gid = np.unique(hk, return_index=True, return_inverse=True)
bvh = BVHTree.FromObject(ob, dg); P0 = V[u][vo[rep]]; N0 = N[rep]; cov = np.zeros(len(rep), bool)
for i in range(len(rep)):
    n = Vector(N0[i]); hit = bvh.ray_cast(Vector(P0[i]) + n * .004, n, .09)
    if hit[0] is not None: cov[i] = True
st_ = np.r_[0, np.cumsum(np.where(Fo[:, 3] < 0, 3, 4))[:-1]]; fi_ = np.repeat(np.arange(len(Fo)), np.where(Fo[:, 3] < 0, 3, 4)); cnt_g = np.bincount(gid).astype(np.float64)
def fill(a):
    a = a.astype(np.float64); g = np.stack([np.bincount(gid, a[:, i], len(rep)) / cnt_g for i in range(a.shape[1])], 1); ok = ~cov.copy()
    for _ in range(6):
        if ok.all(): break
        w = ok[gid].astype(np.float64); fs = np.add.reduceat(g[gid] * w[:, None], st_, 0); fw = np.add.reduceat(w, st_)
        has = fw[fi_] > 0; val = fs[fi_] / np.maximum(fw[fi_], 1e-9)[:, None]; acc = np.stack([np.bincount(gid, val[:, i] * has, len(rep)) for i in range(a.shape[1])], 1); n = np.bincount(gid, has, len(rep))
        new = (~ok) & (n > 0); g[new] = acc[new] / n[new][:, None]; ok |= new
    return g[gid].astype(np.float32)
WALL = np.isin(M[op].astype(str), ['PLASTER', 'BLOCKS', 'BRICK', 'RUBBLE', 'DRYSTONE']); gw = np.zeros(len(rep), bool); gw[gid[WALL[fi_]]] = True; cov &= gw
for k in bs: bs[k] = fill(bs[k])
log('covered corners filled', int(cov.sum()), 'of', len(rep))
for k in bs: bs[k] = smooth(bs[k], 1 if k != 'lamps' else 1)
log('smoothed', {k: (round(float(v.mean()), 3), round(float(np.percentile(v, 99)), 3)) for k, v in bs.items()})
sector = lambda c: np.where(np.hypot(c[:, 0], c[:, 1]) < 8.5, 0, 1 + np.clip(((np.arctan2(c[:, 1], c[:, 0]) + math.pi) / TAU * 6).astype(int), 0, 5))
size, stats = EX.write_static(os.path.join(OUT, id+'.glb'), V[u], Fo, UV[op], M[op], Tn[u], N, bs, sector); log('static glb', round(size / 1e6, 1), 'MB verts', stats, sum(stats.values()))
# transparent / emissive parts: constant light
tr = ~op
if tr.any():
    u2, Ft = sub(tr); n2 = face_normals(V[u2], Ft); vt, Tt, ft, mt = EX.corners(Ft); fid = np.repeat(np.arange(len(Ft)), np.where(Ft[:, 3] < 0, 3, 4)); Nt = EX.corner_normals_np(V[u2], Ft, n2, vt, fid); nct = len(vt); bt = dict(sky=np.full((nct, 3), .6), lobe=np.full((nct, 1), .3), bounce=np.full((nct, 3), .15), lamps=np.full((nct, 3), .2)); s2, st2 = EX.write_static(os.path.join(OUT, id+'_trans.glb'), V[u2], Ft, UV[tr], M[tr], Tn[u2], Nt, bt, lambda c: np.zeros(len(c), int)); log('trans glb', round(s2 / 1e6, 2), 'MB', st2)
