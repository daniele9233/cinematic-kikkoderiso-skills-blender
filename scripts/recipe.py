"""Shared recipe resolution. Use only locally authored/trusted Python."""
from pathlib import Path
import runpy,re
from demos import build
from stage import Stage,presets
def resolve(source, seed=17):
    path=Path(source)
    if path.suffix=='.py':
        name=path.stem
        if not re.fullmatch(r'[A-Za-z0-9_-]+',name):raise ValueError('Unsafe recipe name')
        stage,shot=runpy.run_path(str(path.resolve()))['compose'](seed)
    else:
        name=source
        stage,shot=build(name,seed)
    if not isinstance(stage,Stage) or not stage.parts:raise ValueError('Empty stage')
    key,cam,target,lens=shot
    if key not in presets() or len(cam)!=3 or len(target)!=3 or cam==target or lens<=0:raise ValueError(shot)
    return name,stage,shot
def output(folder):
    root=Path(folder).resolve()
    if any(p.lower() in ('public','world','corralejo','piazza','dune','dunes') for p in root.parts):
        raise ValueError('Choose a separate output directory')
    root.mkdir(exist_ok=True,parents=True)
    return root
