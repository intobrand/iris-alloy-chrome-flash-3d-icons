"""Compile a shared Bob geometry fragment into independently lit preset scenes. Read README.md."""
from pathlib import Path
import argparse, json, math, re, sys, shutil, hashlib, subprocess
ROOT=Path(__file__).resolve().parents[1]
def sha(data):return hashlib.sha256(data).hexdigest()
def xyz(v):
 if not isinstance(v,list) or len(v)!=3 or not all(type(x) in (int,float) and math.isfinite(x) for x in v):raise ValueError("camera vectors require three finite numbers")
 return '('+','.join(str(x) for x in v)+')'
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('geometry',type=Path);p.add_argument('camera',type=Path);p.add_argument('output',type=Path)
 p.add_argument('--single',choices=['A','B']);p.add_argument('--reason');p.add_argument('--quality',choices=['proof','final'],default='proof');p.add_argument('--threads',type=int,default=3);p.add_argument('--bob',default='bob');p.add_argument('--execute',action='store_true')
 a=p.parse_args();spec=json.loads((ROOT/'spec.json').read_text());name=a.geometry.stem;out=a.output.resolve()
 if not re.fullmatch(r'[a-z0-9][a-z0-9-]*',name):p.error('Use a lowercase ASCII geometry stem.')
 if bool(a.single)!=bool(a.reason and a.reason.strip()):p.error('--single and a specific --reason must appear together.')
 if not 1<=a.threads<=64:p.error('threads must be 1..64')
 if out==ROOT or ROOT in out.parents:p.error('Use a separate output directory, not the installed skill.')
 if out.exists() and any(out.iterdir()):p.error('Refusing to overwrite an existing nonempty output; use a new version.')
 lines=[x for x in a.geometry.read_text().splitlines() if x.strip() and not x.lstrip().startswith('#')]
 if not lines: p.error('Empty geometry.')
 marker=re.compile(r'\{\{([a-z]+)/([a-z]+)\}\}')
 for ln in lines:
  if re.search(r'\b(?:camera|light|world|render|mat|texture|load|import)\s*\(',ln):p.error('Runtime or raw material directives do not belong in a geometry fragment.')
  if '=' not in ln or (not ln.lstrip().startswith('_') and len(marker.findall(ln))!=1):p.error('Each visible named part must use one pair {{Arole/Brole}} on one line.')
  for left,right in marker.findall(ln):
   if left not in spec['presets']['A']['materials'] or right not in spec['presets']['B']['materials']:p.error('Unknown role '+left+'/'+right)
 c=json.loads(a.camera.read_text());f=c.get('fov');v=c.get('eye');u=c.get('target')
 if set(c)!={'eye','target','fov'} or type(f) not in (float,int) or not 8<=f<=100 or not math.isfinite(f) or u==v:p.error('Provide distinct eye/target and a finite 8–100 degree fov.')
 cam='camera('+xyz(v)+','+xyz(u)+',fov='+str(f)+')'
 exe=shutil.which(a.bob) if a.execute else None
 if a.execute and not exe:p.error('Bob executable not found. Pass --bob or put Bob on PATH.')
 if exe:
  exe=str(Path(exe).resolve());ver=subprocess.run([exe,'version'],capture_output=True,text=True,check=True).stdout.strip()
  if ver!='bob 1.0.3':p.error('Requires Bob 1.0.3, got '+ver)
 out.mkdir(parents=True,exist_ok=True);q=a.quality;themes=[a.single] if a.single else ['A','B']
 request={'schema':1,'name':name,'quality':q,'themes':themes,'single_edition_reason':a.reason or None,'camera':c,'geometry_sha256':sha(a.geometry.read_bytes()),'threads':a.threads,'resolution':spec['quality'][q]['size'],'version':spec['version']}
 (out/'request.json').write_text(json.dumps(request,indent=2)+'\n')
 author=out/'Authoring';author.mkdir();shutil.copyfile(a.geometry,author/(name+'.bobpart'));shutil.copyfile(a.camera,author/(name+'.camera.json'))
 for t in themes:
  pr=spec['presets'][t];dest=out/'Source'/pr['slug'];dest.mkdir(parents=True);raw=out/'PNG'/pr['theme'];raw.mkdir(parents=True)
  hd=ROOT/'runtime'/'rigs'/pr['hdr'];assert sha(hd.read_bytes())==pr['hdr_sha256'],'HDR signature mismatch'
  shutil.copyfile(hd,dest/pr['hdr']);ind=0 if t=='A' else 1
  mat=pr['materials'];src=[marker.sub(lambda m:mat[m.group(ind+1)],s) for s in lines]
  level=spec['quality'][q];s=level['size'];spp=level['spp'][t];rr=re.sub(r'size=\(\d+,\d+\)',f'size=({s},{s})',pr['render']);rr=re.sub(r'spp=\d+',f'spp={spp}',rr);rr=re.sub(r'threads=\d+',f'threads={a.threads}',rr)
  (dest/(name+'.pipe')).write_text('\n'.join(src+pr['rig']+[cam,rr])+'\n')
  if exe:
   with (dest/(name+'.json')).open('w') as h:subprocess.run([exe,'eval','--scene','--json','--out',name+'.glb','--render',name+'.png',name+'.pipe'],cwd=dest,stdout=h,check=True)
   shutil.copyfile(dest/(name+'.png'),raw/(name+'.png'))
 if exe:subprocess.run([sys.executable,str(ROOT/'runtime/check.py'),str(out)],check=True)
 print('Created',name,','.join(themes),q)
if __name__=='__main__':main()

