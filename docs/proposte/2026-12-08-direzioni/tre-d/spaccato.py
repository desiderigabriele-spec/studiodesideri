# Prova: dalla pianta (SVG) a un esploso assonometrico a linee. Modello di esempio, non una casa reale.
import bpy, re, sys, math
from mathutils import Vector
SVG, OUT = sys.argv[-2], sys.argv[-1]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
def hexc(h):
    c=[int(h[i:i+2],16)/255 for i in (1,3,5)]
    return [x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4 for x in c]+[1]
def mat(name,h,rough=1.0):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes.get("Principled BSDF"); b.inputs["Base Color"].default_value=hexc(h); b.inputs["Roughness"].default_value=rough
    return m
M_carta=mat("carta","#F5F6F4"); M_china=mat("china","#111417"); M_pav=mat("pavimento","#E4E7E3"); M_rosso=mat("rosso","#C8251C"); M_tetto=mat("tetto","#ECEEEB")
casa=bpy.data.collections.new("casa"); ver=bpy.data.collections.new("veranda")
sc.collection.children.link(casa); sc.collection.children.link(ver)
def box(name,x,y,w,d,z0,h,coll,m,top=None):
    # coordinate di pianta: x a destra, y verso il basso -> Blender Y = -y
    bpy.ops.mesh.primitive_cube_add(size=1)
    o=bpy.context.active_object; o.name=name
    o.scale=(w,d,h); o.location=(x+w/2,-(y+d/2),z0+h/2)
    bpy.ops.object.transform_apply(scale=True)
    for c in list(o.users_collection): c.objects.unlink(o)
    coll.objects.link(o); o.data.materials.append(m)
    if top:
        o.data.materials.append(top)
        for p in o.data.polygons:
            if p.normal.z>0.9: p.material_index=1
    return o
H=2.7
src=open(SVG).read().split('<g',1)[1]
for i,r in enumerate(re.findall(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"',src)):
    x,y,w,d=map(float,r); box(f"muro{i}",x,y,w,d,0,H,casa,M_carta,M_china)
box("solaio",-.15,-.15,9.3,7.3,-.25,.25,casa,M_pav)
# tetto a capanna, sollevato (esploso)
L=4.3; e=.45; z=H+L
v=[(-e,e,z),(9+e,e,z),(9+e,-7-e,z),(-e,-7-e,z),(-e,-3.5,z+1.7),(9+e,-3.5,z+1.7)]
f=[(0,1,2,3),(0,4,5,1),(3,2,5,4),(0,3,4),(1,5,2)]
me=bpy.data.meshes.new("tetto"); me.from_pydata(v,[],f); me.update()
t=bpy.data.objects.new("tetto",me); casa.objects.link(t); me.materials.append(M_tetto)
# veranda: quello che sulle carte non c'e' (rosso)
box("v_pav",9,3,3,4,-.25,.25,ver,M_rosso)
for (px,py) in [(11.88,3),(11.88,6.88),(9.02,3)]: box("v_p",px,py,.12,.12,0,2.4,ver,M_rosso)
box("v_t1",9,3,3,.12,2.4,.12,ver,M_rosso); box("v_t2",9,6.88,3,.12,2.4,.12,ver,M_rosso); box("v_t3",11.88,3,.12,4,2.4,.12,ver,M_rosso)
# piano di appoggio
bpy.ops.mesh.primitive_plane_add(size=200,location=(5,-3.5,-.25)); g=bpy.context.active_object; g.data.materials.append(M_carta); g.name="foglio"
# camera assonometrica
tgt=bpy.data.objects.new("mira",None); tgt.location=(5.6,-3.6,3.7); sc.collection.objects.link(tgt)
cam=bpy.data.objects.new("cam",bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera=cam
cam.data.type='ORTHO'; cam.data.ortho_scale=23.5; cam.location=Vector(tgt.location)+Vector((30,-34,30))
c=cam.constraints.new('TRACK_TO'); c.target=tgt; c.track_axis='TRACK_NEGATIVE_Z'; c.up_axis='UP_Y'
# luce
sun=bpy.data.objects.new("sole",bpy.data.lights.new("sole",'SUN')); sc.collection.objects.link(sun)
sun.data.energy=2.2; sun.data.angle=math.radians(12); sun.rotation_euler=(math.radians(50),0,math.radians(-25))
w=bpy.data.worlds.new("w"); w.use_nodes=True; sc.world=w
bg=w.node_tree.nodes["Background"]; bg.inputs[0].default_value=(1,1,1,1); bg.inputs[1].default_value=1.0
# render
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=64
try: sc.cycles.use_denoising=True
except Exception: pass
sc.render.resolution_x=1600; sc.render.resolution_y=1200
sc.view_settings.view_transform='Standard'
sc.render.image_settings.file_format='PNG'; sc.render.filepath=OUT
# linee (Freestyle)
sc.render.use_freestyle=True; sc.render.line_thickness=2.0
vl=sc.view_layers[0]; fs=vl.freestyle_settings
for ls in list(fs.linesets): fs.linesets.remove(ls)
def lineset(name,coll,neg,col,th):
    ls=fs.linesets.new(name); ls.select_by_collection=True; ls.collection=coll; ls.collection_negation=neg
    ls.select_silhouette=True; ls.select_border=True; ls.select_crease=True
    ls.linestyle.color=hexc(col)[:3]; ls.linestyle.thickness=th
    return ls
lineset("china",ver,'EXCLUSIVE',"#111417",2.0)
lineset("rosso",ver,'INCLUSIVE',"#C8251C",2.6)
g.hide_render=False
bpy.ops.render.render(write_still=True)
print("FATTO",OUT)
