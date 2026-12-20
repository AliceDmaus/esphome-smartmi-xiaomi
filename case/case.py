# Small ESP32-C3 SuperMini box with a flat back, glued to the moving head of the Smartmi Air Circulator.
# Dimensions in mm, prints without supports. Needs: numpy trimesh shapely manifold3d matplotlib
import numpy as np, trimesh
from shapely.geometry import box as sbox
from trimesh.creation import extrude_polygon, cylinder, box
IW,ID,IH=44,32,44   # inner width, depth, height (the flat spot on the fan is only 50x50 mm)
WAND,BODEN,BLOCK=2.0,2.0,2.0  # wall, floor, flat back (glue surface)
SPIEL=0.2      # clearance per side between lid and box
AW=IW+2*WAND; AD=BLOCK+ID+WAND; AH=BODEN+IH
def rr(x0,y0,x1,y1,r,z0,z1):
    m=extrude_polygon(sbox(x0+r,y0+r,x1-r,y1-r).buffer(r,quad_segs=16),z1-z0); m.apply_translation([0,0,z0]); return m
def q(x0,x1,y0,y1,z0,z1):
    m=box([x1-x0,y1-y0,z1-z0]); m.apply_translation([(x0+x1)/2,(y0+y1)/2,(z0+z1)/2]); return m
diff=lambda a,*b: trimesh.boolean.difference([a,*b],engine='manifold')
uni=lambda *a: trimesh.boolean.union(list(a),engine='manifold')
# --- box
ab=[rr(-IW/2,BLOCK,IW/2,BLOCK+ID,2,BODEN,AH+1)]
for x in (-15,-9,-3,3,9,15):               # vents in the floor
    ab.append(q(x-1.25,x+1.25,BLOCK+6,BLOCK+ID-6,-1,BODEN+1))
ab.append(q(-7,7,AD-1.2,AD+1,AH-1.6,AH+1))   # grip to lift the lid
body=diff(rr(-AW/2,0,AW/2,AD,4,0,AH),*ab)
# --- lid (printed plate down)
s=SPIEL
lippe=diff(rr(-IW/2+s,BLOCK+s,IW/2-s,BLOCK+ID-s,1.8,1.5,7), rr(-IW/2+s+1.6,BLOCK+s+1.6,IW/2-s-1.6,BLOCK+ID-s-1.6,0.6,2,8))
lid=uni(rr(-AW/2,0,AW/2,AD,4,0,2),lippe)
lid=diff(lid,q(-6,6,-1,BLOCK+8,-1,9))   # cable slot, open to the back
for n,m in (('box',body),('lid',lid)):
    assert m.is_watertight and m.body_count==1,(n,m.is_watertight,m.body_count)
    print(n,np.round(m.extents,1),'cm3',round(m.volume/1000,1))
# check the fit: lid turned over onto the box
d=lid.copy(); d.apply_transform(np.diag([-1,1,-1,1.])); d.apply_translation([0,0,AH+2])
def vol(a,b):
    i=trimesh.boolean.intersection([a,b],engine='manifold'); return 0 if i.is_empty else i.volume
print('lid/box overlap',round(vol(d,body),3))
body.export('box.stl')
dd=lid.copy(); dd.export('lid.stl')
p=lid.copy(); p.apply_translation([AW+8,0,0]); trimesh.util.concatenate([body,p]).export('box-and-lid.stl')
# --- preview image
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
def bild(teile,blick,S=9.5,H=1050,B=900):      # tiny z-buffer renderer, no GPU needed
    f=np.array(blick,float);f/=np.linalg.norm(f);re=np.cross([0,0,1],f);re/=np.linalg.norm(re);ob=np.cross(f,re)
    li=f*.6+re*.35+ob*.7;li/=np.linalg.norm(li)
    alle=np.vstack([m.vertices for m,_ in teile]);mi=np.array([(alle@v).min()+(alle@v).max() for v in (re,ob)])/2
    Z=np.full((H,B),-1e9);I=np.ones((H,B,3))
    for m,c in teile:
        for t,n in zip(m.triangles,m.face_normals):
            if n@f<=0: continue
            x=(t@re-mi[0])*S+B/2;y=H/2-(t@ob-mi[1])*S;z=t@f
            x0,x1=max(int(x.min()),0),min(int(x.max())+2,B);y0,y1=max(int(y.min()),0),min(int(y.max())+2,H)
            if x0>=x1 or y0>=y1: continue
            X,Y=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1));D=(y[1]-y[2])*(x[0]-x[2])+(x[2]-x[1])*(y[0]-y[2])
            if abs(D)<1e-9: continue
            a=((y[1]-y[2])*(X-x[2])+(x[2]-x[1])*(Y-y[2]))/D;b=((y[2]-y[0])*(X-x[2])+(x[0]-x[2])*(Y-y[2]))/D;e=-1e-6
            zz=a*z[0]+b*z[1]+(1-a-b)*z[2];ok=(a>=e)&(b>=e)&(1-a-b>=e)&(zz>Z[y0:y1,x0:x1])
            Z[y0:y1,x0:x1][ok]=zz[ok];I[y0:y1,x0:x1][ok]=np.array(c)*(.35+.65*max(n@li,0))
    return I
hoch=d.copy(); hoch.apply_translation([0,0,22])
W=[.96,.96,.98];B_=[.45,.7,.95];G=[.68,.7,.73]
f,ax=plt.subplots(1,3,figsize=(13.5,5.6),facecolor='white')
for a,(t,bl,ti) in zip(ax,[([(body,W),(d,B_)],(1,1.3,.8),'Closed'),([(body,W),(hoch,B_)],(1,1.3,1.1),'Lid lifted'),([(body,W),(hoch,B_)],(1,-1.3,.7),'Back = glue surface')]):
    a.imshow(bild(t,bl));a.axis('off');a.set_title(ti,fontsize=15)
plt.tight_layout();plt.savefig('preview.png',dpi=110)
