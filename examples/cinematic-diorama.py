"""Original synthetic Blender 4.x diorama lab; no external data/assets.
Run: blender -b --python cinematic-diorama.py -- --output /tmp/diorama --preview
Writes a new scene and optional still; never opens/edits an existing project.
"""
import argparse
import math
import random
import sys
from pathlib import Path

import bpy
from mathutils import Vector

parser = argparse.ArgumentParser()
parser.add_argument("--output", required=True, type=Path)
parser.add_argument("--preview", action="store_true")
args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
dst = args.output.resolve()
dst.mkdir(parents=True, exist_ok=True)
blend = dst / "synthetic-diorama.blend"
still = dst / "synthetic-diorama.png"
if blend.exists() or (args.preview and still.exists()):
    raise SystemExit("Refusing to overwrite lab outputs; choose a new directory")

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
rng = random.Random(351)

def material(name, rgb, roughness=.65, metallic=0):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*rgb, 1)
    m.use_nodes = True
    p = m.node_tree.nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value = (*rgb, 1)
    p.inputs["Roughness"].default_value = roughness
    p.inputs["Metallic"].default_value = metallic
    return m

soil = [material("North / pale winter", (.47,.55,.62)), material("East / spring rose", (.38,.23,.27)),
        material("South / summer moss", (.12,.24,.18)), material("West / autumn ochre", (.43,.20,.075))]
body = material("Ivory plaster", (.66,.49,.32))
roof = material("Slate roof", (.085,.10,.14))
gold = material("Warm copper", (.64,.31,.10), .32, .55)
water = material("River / painted blue", (.045,.18,.23), .22, .15)
road = material("Sandstone road", (.31,.24,.14))
base = material("Diorama walnut", (.085,.036,.021))

def river_x(y):
    return 2.2 * math.sin(y*.24)

def height(x,y):
    r = abs(x-river_x(y))
    hills = 1.9*math.exp(-((x+10)**2+(y-6)**2)/38) + 1.7*math.exp(-((x-10)**2+(y+7)**2)/48)
    return .25 + hills + .11*math.sin(.7*x)*math.cos(.56*y) * min(1, r/2)

def region(x,y):
    if abs(y) >= abs(x):
        return 0 if y >= 0 else 2
    return 1 if x >= 0 else 3

def mesh(name, verts, faces, mats, indices=None):
    data = bpy.data.meshes.new(name)
    data.from_pydata(verts, [], faces)
    data.update()
    for m in mats:
        data.materials.append(m)
    if indices:
        for poly, idx in zip(data.polygons,indices):
            poly.material_index=idx
    return data

def object_at(name,data,loc,scale=(1,1,1),collection=None):
    o=bpy.data.objects.new(name,data)
    (collection or scene.collection).objects.link(o)
    o.location=loc
    o.scale=scale
    return o

def cube_data():
    return mesh("Shared building body",
        [(-.5,-.5,0),(.5,-.5,0),(.5,.5,0),(-.5,.5,0),(-.5,-.5,1),(.5,-.5,1),(.5,.5,1),(-.5,.5,1)],
        [(0,3,2,1),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],[body])

def roof_data():
    return mesh("Shared pitched roof",
        [(-.58,-.58,0),(.58,-.58,0),(.58,.58,0),(-.58,.58,0),(0,-.58,.42),(0,.58,.42)],
        [(0,1,4),(3,5,2),(0,4,5,3),(1,2,5,4),(0,3,2,1)],[roof])

n=64; extent=16
verts=[]; faces=[]; indices=[]
for j in range(n+1):
    y=-extent+2*extent*j/n
    for i in range(n+1):
        x=-extent+2*extent*i/n
        verts.append((x,y,height(x,y)))
for j in range(n):
    for i in range(n):
        a=j*(n+1)+i
        faces.append((a,a+1,a+n+2,a+n+1))
        indices.append(region(-extent+2*extent*(i+.5)/n,-extent+2*extent*(j+.5)/n))
object_at("Four art-directed regions",mesh("Terrain grid",verts,faces,soil,indices),(0,0,0))

# Curved river ribbon follows the same height function; roads and footprints avoid it.
verts=[]; faces=[]
for i in range(129):
    y=-16+32*i/128; x=river_x(y)
    for sign in (-1,1):
        xx=x+sign*.8
        verts.append((xx,y,height(xx,y)+.035))
    if i: faces.append((2*i-2,2*i-1,2*i+1,2*i))
object_at("River ribbon",mesh("River surface",verts,faces,[water]),(0,0,0))
for sign in (-1,1):
    verts=[];faces=[]
    for i in range(129):
        y=-15.5+31*i/128;x=river_x(y)+sign*2.1
        for offset in (-.38,.38):
            xx=x+offset;verts.append((xx,y,height(xx,y)+.045))
        if i:faces.append((2*i-2,2*i-1,2*i+1,2*i))
    object_at(f"Road {sign}",mesh(f"Road strip {sign}",verts,faces,[road]),(0,0,0))

# Chunk collections plus linked mesh data. This is not proof of engine draw-call batching.
bodies=cube_data(); roofs=roof_data(); count=0; footprints=[]
for ix in range(-13,14,2):
    for iy in range(-13,14,2):
        x=ix+rng.uniform(-.25,.25); y=iy+rng.uniform(-.25,.25)
        if abs(x-river_x(y))<3.15 or height(x,y)>1.5:continue
        key=f"Cell {math.floor(x/8):+d} {math.floor(y/8):+d}"
        col=bpy.data.collections.get(key)
        if col is None:
            col=bpy.data.collections.new(key);scene.collection.children.link(col)
        w=rng.uniform(.67,1.22); d=rng.uniform(.78,1.38); h=rng.uniform(.45,1.1)
        z=height(x,y)
        footprints.append((x,y,w,d))
        object_at(f"Building {count:03d}",bodies,(x,y,z),(w,d,h),col)
        object_at(f"Roof {count:03d}",roofs,(x,y,z+h),(w,d,w),col)
        count+=1
assert count>80
assert sum(o.data==bodies for o in bpy.data.objects if o.type=="MESH")==count

# Region-specific canopy palette and linked geometry, not unique tree meshes.
trunk_material=material("Bark",(.10,.052,.026))
canopies=[material("Winter pine",(.18,.32,.29)),material("Blossom",(.74,.32,.42)),
          material("Summer canopy",(.10,.34,.16)),material("Autumn leaves",(.72,.28,.055))]
trunk=mesh("Tree trunk",[(-.12,-.12,0),(.12,-.12,0),(.12,.12,0),(-.12,.12,0),
                      (-.07,-.07,.75),(.07,-.07,.75),(.07,.07,.75),(-.07,.07,.75)],
           [(0,3,2,1),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],[trunk_material])
crown_meshes=[]
for i,m in enumerate(canopies):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1)
    temp=bpy.context.object;data=temp.data
    data.name=f"Shared region canopy {i}"
    data.materials.append(m)
    crown_meshes.append(data)
    bpy.data.objects.remove(temp,do_unlink=True)
trees=bpy.data.collections.new("Seeded region vegetation");scene.collection.children.link(trees)
trees_count=0
for _ in range(1200):
    x0=rng.uniform(-15.5,15.5);y0=rng.uniform(-15.5,15.5)
    if abs(x0-river_x(y0))<3.15 or (x0-8)**2+(y0-5)**2<7:continue
    if any(abs(x0-u)<w*.63+.27 and abs(y0-v)<d*.63+.27 for u,v,w,d in footprints):continue
    if rng.random()>.45 and abs(x0)<11 and abs(y0)<11:continue
    size=rng.uniform(.35,.72);z0=height(x0,y0)
    object_at(f"Tree trunk {trees_count}",trunk,(x0,y0,z0),(size,size,size),trees)
    o=object_at(f"Tree canopy {trees_count}",crown_meshes[region(x0,y0)],(x0,y0,z0+size*.85),(size*.56,size*.53,size*.68),trees)
    o.rotation_euler.z=rng.uniform(0,math.tau)
    trees_count+=1
    if trees_count>=320:break
assert trees_count>=100

# A bespoke three-tier landmark, animated by ordered floor/roof reveal.
def block(name,loc,scale,material,bevel=.04):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc)
    o=bpy.context.object; o.name=name; o.scale=scale
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    o.data.materials.append(material)
    b=o.modifiers.new("Soft carved edge","BEVEL");b.width=bevel;b.segments=3
    o.modifiers.new("Weighted normals","WEIGHTED_NORMAL")
    return o
x,y=8,5; z=height(x,y)
block("Landmark plinth",(x,y,z+.14),(3.4,3.4,.28),base)
for level,width in enumerate((2.8,2.2,1.6)):
    floor=z+.28+level*.75
    a=block(f"Landmark tier {level+1}",(x,y,floor+.30),(width,width,.6),gold)
    b=block(f"Landmark eave {level+1}",(x,y,floor+.64),(width+0.35,width+0.35,.18),roof)
    for o,offset in ((a,0),(b,6)):
        end=o.location.copy();o.location.z-=1.1;o.keyframe_insert(data_path="location",frame=10+level*14+offset)
        o.location=end;o.keyframe_insert(data_path="location",frame=29+level*14+offset)
block("Base",(0,0,-.44),(33,33,.8),base,.16)

def aim(o,point):
    o.rotation_euler=(Vector(point)-o.location).to_track_quat("-Z","Y").to_euler()

def camera(name,loc,target,lens):
    data=bpy.data.cameras.new(name);o=object_at(name,data,loc);aim(o,target);data.lens=lens;return o

wide=camera("Overview / establish",(28,-34,32),(0,0,0),37)
wide.keyframe_insert(data_path="location",frame=1);wide.keyframe_insert(data_path="rotation_euler",frame=1)
wide.location=(23,-29,27);aim(wide,(0,0,0))
wide.keyframe_insert(data_path="location",frame=60);wide.keyframe_insert(data_path="rotation_euler",frame=60)
detail=camera("Landmark / reveal",(14,-3,6),(x,y,z+1.3),50)
detail.keyframe_insert(data_path="location",frame=61);detail.keyframe_insert(data_path="rotation_euler",frame=61)
detail.location=(12,1,4.6);aim(detail,(x,y,z+1.3))
detail.keyframe_insert(data_path="location",frame=120);detail.keyframe_insert(data_path="rotation_euler",frame=120)
scene.timeline_markers.new("Establish",frame=1).camera=wide
scene.timeline_markers.new("Reveal",frame=61).camera=detail
scene.camera=wide
scene.frame_start=1;scene.frame_end=120;scene.render.fps=24

for name,loc,power,size,color in (
    ("Warm key",(4,-12,25),4200,16,(1,.74,.45)),
    ("Cool fill",(-14,3,16),2200,18,(.55,.72,1))):
    data=bpy.data.lights.new(name,"AREA");data.energy=power;data.shape="DISK";data.size=size;data.color=color
    o=object_at(name,data,loc);aim(o,(0,0,0))
world=bpy.data.worlds.new("Studio world");scene.world=world;world.use_nodes=True
world.node_tree.nodes["Background"].inputs[0].default_value=(.28,.33,.42,1)
world.node_tree.nodes["Background"].inputs[1].default_value=.45
scene.render.engine="CYCLES";scene.cycles.device="CPU";scene.cycles.samples=32
scene.cycles.use_denoising=False
scene.render.resolution_x=640;scene.render.resolution_y=480;scene.render.resolution_percentage=100
scene.render.image_settings.file_format="PNG"
scene.frame_set(55)
scene.render.filepath=str(still)
bpy.ops.wm.save_as_mainfile(filepath=str(blend))
print(f"LAB: {count} building instances, {count} roof instances, 2 shared building meshes, {trees_count} trees, 2 cameras, 120 frames.")
if args.preview:
    bpy.ops.render.render(write_still=True)
