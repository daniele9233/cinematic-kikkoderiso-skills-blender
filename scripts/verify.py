"""Reopen packed Blender deliverables in an isolated background process."""
import bpy,sys,json
from pathlib import Path
if not bpy.app.background: raise RuntimeError("Run as a background process")
for arg in sys.argv[sys.argv.index('--')+1:]:
    p=Path(arg).resolve()
    bpy.ops.wm.open_mainfile(filepath=str(p),load_ui=False,use_scripts=False)
    sc=bpy.context.scene
    images=[im for im in bpy.data.images if im.source in ('FILE','TILED')]
    missing=[im.name for im in images if not im.packed_file]
    mesh=[obj for obj in sc.objects if obj.type=='MESH']
    issues=[obj.name for obj in mesh if not obj.data.uv_layers or not obj.data.color_attributes.get('tint') or not obj.data.materials]
    result=dict(scene=p.stem,meshes=len(mesh),packed=len(images)-len(missing),external=missing,missing_channels=issues,cycles=sc.render.engine,camera=sc.camera.name if sc.camera else None,seed=sc.get('seed'))
    print(json.dumps(result),flush=True)
    if not mesh or missing or issues or not sc.camera or sc.render.engine!='CYCLES':raise RuntimeError(result)
