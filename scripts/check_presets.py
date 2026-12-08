"""Compile all preset node trees and load texture pixels with Blender."""
import bpy,sys
from pathlib import Path
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).parent))
from olw import mats
keys=[k for k in mats.TABLE if not k.startswith('_')]
for key in keys:
    m=mats.get(key)
    assert m.use_nodes and any(n.type=='OUTPUT_MATERIAL' and n.inputs[0].is_linked for n in m.node_tree.nodes),key
for p in (Path(mats.WEB)).iterdir():
    if p.suffix.lower() not in ('.jpg','.png'):continue
    im=bpy.data.images.load(str(p),check_existing=True)
    if min(im.size)<1:raise RuntimeError(p.name)
print('PRESETS OK',len(keys),'material trees',len(list(Path(mats.WEB).iterdir())),'files')
