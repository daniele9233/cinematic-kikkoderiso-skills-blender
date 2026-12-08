import sys,os,runpy,bpy,json,importlib.util
from pathlib import Path
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base));sys.dont_write_bytecode=True
from recipe import resolve,output
from stage import view
args=sys.argv[sys.argv.index('--')+1:]
source,folder,mode=args[:3]
if not mode.isalnum(): raise ValueError(mode)
out=output(folder)
if not bpy.app.background:raise RuntimeError('Start a dedicated background process')
sc=view.reset()
def create():
 global stage,shot,id
 id,stage,shot=resolve(source,int(args[3]) if len(args)>3 else 17)
 stage.assemble(*shot)
if os.getenv('BLENDER_MCP_ADDON'):
 spec=importlib.util.spec_from_file_location('blender_mcp',os.environ['BLENDER_MCP_ADDON'])
 addon=importlib.util.module_from_spec(spec);sys.modules[spec.name]=addon;spec.loader.exec_module(addon)
 import __main__
 __main__.create_stage=create
 addon.register();server=addon.BlenderMCPServer()
 reply=server.execute_command({'type':'execute_code','params':{'code':'import __main__; __main__.create_stage(); print(len(bpy.context.scene.objects))'}})
 print('MCP',reply,flush=True)
 if reply['status']!='success' or not reply['result'].get('executed'):raise RuntimeError(reply)
else:create()
final=mode=='final'
sc.render.resolution_percentage=100;sc.render.resolution_x=1920 if final else 864;sc.render.resolution_y=1080 if final else 486
sc.cycles.samples=80 if final else 10;sc.cycles.max_bounces=8;sc.cycles.transparent_max_bounces=12
sc.render.image_settings.file_format='PNG';sc.render.filepath=str(out/(id+'-'+mode+'.png'))
if final:
 sc.render.filepath='//'+id+'-final.png'
 bpy.ops.file.pack_all()
 bpy.ops.wm.save_as_mainfile(filepath=str(out/(id+'.blend')),compress=True)
sc.render.filepath=str(out/(id+'-'+mode+'.png'))
(out/(id+'-'+mode+'.json')).write_text(json.dumps(dict(camera=shot,triangles=sum(g.tris() for _,g in stage.parts),objects=len(sc.objects),lights=len(stage.lights),materials=len(bpy.data.materials),seed=stage.seed),indent=2))
bpy.ops.render.render(write_still=True)

