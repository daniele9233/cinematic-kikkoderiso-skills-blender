import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { MeshoptDecoder } from 'meshoptimizer';
await MeshoptDecoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'meshopt.decoder': MeshoptDecoder});
for (const path of process.argv.slice(2)) {
  const root = (await io.read(path)).getRoot();
  const ps = root.listMeshes().flatMap(m=>m.listPrimitives());
  if (!ps.length || !root.listExtensionsUsed().some(e=>e.extensionName==='EXT_meshopt_compression')) throw Error(path);
  for (const p of ps) {
    for (const key of ['POSITION','NORMAL','TEXCOORD_0','_TINT','_BA','_BB','_BC']) {
      const a=p.getAttribute(key);
      if (!a || a.getCount()!==p.getAttribute('POSITION').getCount() || !a.getArray().every(Number.isFinite)) throw Error(path+' '+key);
    }
    if (!p.getIndices().getArray().every(i=>i<p.getAttribute('POSITION').getCount())) throw Error('Index out of range');
  }
  console.log(path,ps.length,'primitives decoded, channels and indices OK');
}
