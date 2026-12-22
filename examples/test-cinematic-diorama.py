import bpy
s=bpy.context.scene
b=[o for o in bpy.data.objects if o.name.startswith('Building ')]
r=[o for o in bpy.data.objects if o.name.startswith('Roof ')]
t=[o for o in bpy.data.objects if o.name.startswith('Tree canopy ')]
assert len(b)==len(r)==125 and len({o.data.name for o in b})==len({o.data.name for o in r})==1
assert len(t)==320 and len({o.data.name for o in t})<=4
assert len(s.timeline_markers)==2 and s.frame_end==120
s.frame_set(1); assert s.camera.name.startswith("Overview")
start=bpy.data.objects["Landmark tier 1"].location.z
s.frame_set(60); assert s.camera.name.startswith("Overview")
assert bpy.data.objects["Landmark tier 1"].location.z>start
s.frame_set(90); assert s.camera.name.startswith("Landmark")
assert len(bpy.data.meshes["Terrain grid"].polygons)==4096
print("PASS: 125 shared body + 125 roof instances, 320 tree crowns, terrain/markers/assembly verified on reload.")
