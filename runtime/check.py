"""Verify native paired assets, produce application previews and unscaled-size evaluations."""
from pathlib import Path
import json,sys,hashlib,struct,re
from PIL import Image
PKG=Path(__file__).resolve().parents[1]
def sha(b):return hashlib.sha256(b).hexdigest()
def require(o,msg):
 if not o:raise ValueError(msg)
def glb(data):
 require(data[:4]==b'glTF' and struct.unpack_from('<I',data,4)[0]==2,'Not a GLB2')
 length=struct.unpack_from('<I',data,12)[0];j=json.loads(data[20:20+length]);blob=data[28+length:]
 def accessor(i):
  a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];off=v.get('byteOffset',0)+a.get('byteOffset',0);unit={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]*{5121:1,5123:2,5125:4,5126:4}[a['componentType']];stride=v.get('byteStride',unit);n=a['count']
  require(stride>=unit and off+(n-1)*stride+unit<=len(blob),'GLB accessor bounds')
  payload=blob[off:off+n*unit] if stride==unit else b''.join(blob[off+k*stride:off+k*stride+unit] for k in range(n))
  return [n,a['type'],a['componentType'],sha(payload)]
 geometry={m['name']:[{**{k:accessor(i) for k,i in p['attributes'].items()},'indices':accessor(p['indices'])} for p in m['primitives']] for m in j['meshes']}
 nodes=[{k:n[k] for k in ('mesh','camera','name','translation','scale','rotation','matrix') if k in n} for n in j['nodes'] if 'mesh'in n or 'camera'in n]
 return geometry,nodes,j.get('cameras'),j.get('materials')
def main():
 if len(sys.argv)!=2:raise SystemExit('Usage: python runtime/check.py OUTPUT')
 out=Path(sys.argv[1]);q=json.loads((out/'request.json').read_text());sp=json.loads((PKG/'spec.json').read_text());n=q['name'];size=q['resolution'];themes=q['themes']
 require(themes==['A','B'] or (themes in (['A'],['B']) and q['single_edition_reason']),'Missing paired edition / exception.')
 report={'name':n,'quality':q['quality'],'version':q['version'],'themes':{},'single_edition_reason':q['single_edition_reason'],'human_review':'Not assessed by this program.'};pairs=[];ph=[];qdir=out/'QA';qdir.mkdir(exist_ok=True)
 for t in themes:
  pr=sp['presets'][t];source=out/'Source'/pr['slug'];raw=out/'PNG'/pr['theme']/(n+'.png');data=raw.read_bytes();require(data==(source/(n+'.png')).read_bytes(),'Delivery PNG differs from native render')
  im=Image.open(raw);require(im.mode=='RGBA' and im.size==(size,size),'Unexpected mode or size');a=im.getchannel('A');h=a.histogram();bb=a.getbbox()
  require(bool(bb) and min(bb[:2])>0 and max(bb[2:])<size and h[0] and h[255] and sum(h[1:255]),'Empty, clipped or non-antialiased alpha coverage')
  src=(source/(n+'.pipe')).read_text();cams=[l for l in src.splitlines() if l.lstrip().startswith('camera(')];require(len(cams)==1,'Expected one camera')
  geomlines=[re.sub(r'mat\("[^"]+",[^\n]*?\)(?=\s*(?:\||$))','{{ROLE}}',s) for s in src.splitlines() if '=' in s and 'mat('in s]
  rendered=json.loads((source/(n+'.json')).read_text());geom,nodes,camera,mats=glb((source/(n+'.glb')).read_bytes())
  require(rendered['ok'] and len(geom)>0 and len(rendered['parts'])==len(geom) and all(v.get('watertight') for v in rendered['parts'].values()),'Empty, partial or non-watertight scene')
  require(sha((source/pr['hdr']).read_bytes())==pr['hdr_sha256'],'Wrong local HDR')
  require([l for l in src.splitlines() if l.startswith(('world(','light('))]==pr['rig'],'Unapproved optical rig')
  material_calls=re.findall(r'mat\("[^"]+",[^\n]*?\)(?=\s*(?:\||$))',src,flags=re.M)
  require(material_calls and set(material_calls)<=set(pr['materials'].values()),'Unapproved material')
  if t=='B':require(all(m['pbrMetallicRoughness']['metallicFactor']>=.999 for m in mats),'Dark edition contains nonmetal')
  native=rendered['render'];spp=sp['quality'][q['quality']]['spp'][t];require(f'render {size}x{size} spp={spp} bounces={pr["bounces"]}' in native,'Unexpected native render settings')
  if t=='B':back=Image.new('RGBA',im.size,'#0A0B0F')
  else:
   b=bytearray();span=max(1,size-1)
   for y in range(size):
    for x in range(size):b.extend([203+(23*x+3*y)//span,201+(27*x+4*y)//span,234+(15*x+2*y)//span])
   back=Image.frombytes('RGB',im.size,bytes(b)).convert('RGBA')
  back.alpha_composite(im);bg=back.convert('RGB');dest=out/'Preview'/pr['theme'];dest.mkdir(parents=True,exist_ok=True);bg.save(dest/(n+'.png'))
  sizes=qdir/'Sizes'/pr['theme'];sizes.mkdir(parents=True,exist_ok=True)
  for s in (64,128):
   if s<=size:bg.resize((s,s),Image.Resampling.LANCZOS).save(sizes/(n+'-'+str(s)+'.png'))
  report['themes'][t]={'mode':'RGBA','dimensions':list(im.size),'sha256':sha(data),'pixel_sha256':sha(im.tobytes()),'bbox':bb,'alpha_counts':{'clear':h[0],'partial':sum(h[1:255]),'opaque':h[255]},'watertight_meshes':len(geom),'all_named_meshes':sorted(geom),'native':native,'hdr_sha256':pr['hdr_sha256'],'geometry_sha256':sha(json.dumps(geom,sort_keys=True).encode()),'application_background':'#0A0B0F' if t=='B' else 'Lavender gradient (spec.json)','palette_locked':True,'rig_locked':True}
  pairs.append((geom,nodes,camera,cams,geomlines));ph.append(sha(im.tobytes()))
 if len(pairs)==2:
  require(pairs[0]==pairs[1],'Mesh, orientation, camera or geometric operations changed between editions');require(ph[0]!=ph[1],'Identical RGBA pixels: not two real appearances')
  report['pair']={'identical_meshes_nodes_camera_and_source_geometry':True,'distinct_native_rgba':True}
 else:report['pair']='Not requested; reason recorded.'
 (qdir/(n+'.json')).write_text(json.dumps(report,indent=2)+'\n');print('Verified',n,'/'.join(themes))
if __name__=='__main__':main()

