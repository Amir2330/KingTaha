# AMIR EMPIRE — Blender character builder
# Run in Blender 4.x: Scripting > Open > Run Script.
# Exports a game-ready GLB to the same folder as this script.

import bpy, math, os
from mathutils import Vector

# Clean scene
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
for datablocks in (bpy.data.meshes, bpy.data.curves, bpy.data.materials, bpy.data.armatures):
    pass

def material(name, color, metallic=0.0, roughness=0.55):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    m.use_nodes = True
    p = m.node_tree.nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value = (*color, 1)
    p.inputs["Metallic"].default_value = metallic
    p.inputs["Roughness"].default_value = roughness
    return m

wine = material("Royal Burgundy Velvet", (0.22,0.018,0.045), 0, .78)
red = material("Crimson Cape", (0.38,0.018,0.045), 0, .8)
gold = material("Hammered Royal Gold", (0.72,0.43,0.10), .78, .28)
gold2 = material("Embroidery Gold", (0.95,0.69,0.24), .58, .32)
skin = material("Warm Skin", (0.56,0.31,0.20), 0, .72)
hair = material("Dark Hair", (0.025,0.018,0.022), 0, .82)
black = material("Boot Leather", (0.025,0.021,0.023), .05, .5)
gem = material("Ruby", (0.48,0.008,0.018), .45, .2)
white = material("Eye Ivory", (0.82,0.72,0.58), 0, .4)

parts = {}
def remember(obj, bone):
    parts.setdefault(bone, []).append(obj)
    return obj

def uv(name, loc, scale, mat, bone, seg=32, rings=20):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=rings, location=loc)
    o=bpy.context.object; o.name=name; o.scale=scale; bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.materials.append(mat); bpy.ops.object.shade_smooth()
    return remember(o,bone)

def cube(name, loc, scale, mat, bone, bevel=.04):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o=bpy.context.object; o.name=name; o.dimensions=scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.materials.append(mat)
    if bevel:
        mod=o.modifiers.new("Soft tailored edges","BEVEL"); mod.width=bevel; mod.segments=3
        o.modifiers.new("Weighted corner normals","WEIGHTED_NORMAL")
    return remember(o,bone)

def cylinder(name, loc, radius, depth, mat, bone, vertices=32, radius2=None):
    if radius2 is None: radius2=radius
    bpy.ops.mesh.primitive_cone_add(vertices=vertices, radius1=radius2, radius2=radius, depth=depth, location=loc)
    o=bpy.context.object; o.name=name; o.data.materials.append(mat)
    for p in o.data.polygons: p.use_smooth=True
    return remember(o,bone)

def curve_line(name, points, bevel, mat, bone):
    c=bpy.data.curves.new(name,"CURVE"); c.dimensions='3D'; c.bevel_depth=bevel; c.bevel_resolution=3
    s=c.splines.new('POLY'); s.points.add(len(points)-1)
    for p,co in zip(s.points,points): p.co=(*co,1)
    o=bpy.data.objects.new(name,c); bpy.context.collection.objects.link(o); o.data.materials.append(mat)
    return remember(o,bone)

# Legs and boots
for side, label in [(-1,"L"),(1,"R")]:
    x=side*.19
    cylinder("Boot shaft "+label,(x,-.015,.27),.105,.48,black,"shin_"+label,24,.13)
    cube("Boot toe "+label,(x,-.105,.075),(.24,.34,.12),black,"shin_"+label,.055)
    cylinder("Trouser leg "+label,(x,0,.68),.105,.48,wine,"shin_"+label,24,.12)
    # gold piping on outer trouser seam
    curve_line("Trouser gold piping "+label,[(x+side*.095,-.09,.46),(x+side*.095,-.09,.82)],.009,gold2,"shin_"+label)

# Torso, waist, chest
cylinder("Royal tunic body",(0,0,1.18),.34,.88,wine,"spine",40,.43)
uv("Upper chest",(0,-.005,1.58),(.38,.25,.25),wine,"spine")
cube("Waist belt",(0,-.012,.91),(.72,.49,.13),black,"spine",.035)
cube("Gold belt plate",(0,-.275,.92),(.18,.045,.19),gold,"spine",.025)
uv("Ruby belt jewel",(0,-.31,.93),(.055,.025,.065),gem,"spine",20,12)
# Front embroidered panel
cube("Embroidered chest panel",(0,-.263,1.47),(.23,.035,.56),red,"spine",.025)
for z in [1.25,1.39,1.53,1.67]:
    uv("Gold chest stud",(0,-.294,z),(.028,.018,.028),gold2,"spine",16,10)
# Ornamental border lines on tunic front
for x in [-.27,.27]:
    curve_line("Coat gold border",[(x,-.235,.82),(x*1.08,-.24,1.16),(x*.95,-.24,1.62)],.012,gold2,"spine")

# Neck and head
cylinder("Neck",(0,0,1.78),.105,.22,skin,"head",24)
uv("Head",(0,-.015,2.02),(.235,.22,.29),skin,"head",40,28)
# ears, nose, eyes, brows
for side,label in [(-1,"L"),(1,"R")]:
    uv("Ear "+label,(side*.235,-.005,2.02),(.055,.055,.085),skin,"head",20,12)
    uv("Eye white "+label,(side*.09,-.218,2.065),(.044,.018,.027),white,"head",20,12)
    uv("Eye pupil "+label,(side*.09,-.237,2.064),(.016,.009,.019),hair,"head",16,10)
    cube("Eyebrow "+label,(side*.09,-.224,2.112),(.09,.022,.018),hair,"head",.008)
uv("Nose",(0,-.238,2.015),(.035,.05,.065),skin,"head",20,12)
uv("Hair cap",(0,.005,2.22),(.245,.23,.14),hair,"head",32,16)
for side in [-1,1]:
    uv("Side hair",(side*.205,.005,2.105),(.055,.13,.16),hair,"head",20,12)

# Arms, sleeves, hands and ornate shoulder guards
for side,label in [(-1,"L"),(1,"R")]:
    upper=cylinder("Velvet sleeve "+label,(side*.48,0,1.48),.13,.48,wine,"upperarm_"+label,28,.16)
    upper.rotation_euler[1]=side*-.22
    cylinder("Forearm sleeve "+label,(side*.57,-.005,1.16),.095,.34,wine,"forearm_"+label,24,.12)
    uv("Hand "+label,(side*.59,-.015,.96),(.085,.075,.105),skin,"hand_"+label)
    uv("Gold pauldron "+label,(side*.39,0,1.69),(.22,.23,.14),gold,"upperarm_"+label)
    uv("Pauldron inset "+label,(side*.39,-.19,1.69),(.13,.045,.085),wine,"upperarm_"+label)
    for i in range(3):
        uv("Pauldron rivet "+label,(side*(.29+i*.1),-.23,1.70),(.022,.016,.022),gold2,"upperarm_"+label,12,8)

# Crown: gold circlet, five points, ruby centerpiece
cylinder("Crown circlet",(0,0,2.34),.245,.085,gold,"head",40,.245)
for i in range(7):
    a=2*math.pi*i/7
    x=.22*math.cos(a); y=.22*math.sin(a)
    cylinder("Crown fleur point",(x,y,2.46),.045,.22,gold,"head",5,.012)
    uv("Crown ruby",(x,y-.012,2.43),(.027,.025,.034),gem,"head",16,10)
uv("Crown central ruby",(0,-.242,2.37),(.055,.025,.07),gem,"head",24,16)
# Gold crown band detail
for i in range(12):
    a=2*math.pi*i/12
    uv("Crown band stud",(.245*math.cos(a),.245*math.sin(a),2.35),(.018,.018,.018),gold2,"head",12,8)

# Flowing cape behind the king, shaped as a tapered drape
verts=[(-.25,.17,1.72),(.25,.17,1.72),(-.52,.23,.12),(.52,.23,.12),
       (-.25,.18,1.72),(-.52,.23,.12),(-.10,.26,.08),
       (.25,.18,1.72),(.10,.26,.08),(.52,.23,.12)]
faces=[(0,1,2),(1,3,2),(4,5,6),(7,8,9)]
me=bpy.data.meshes.new("Cape cloth mesh"); me.from_pydata(verts,[],faces); me.materials.append(red); me.update()
cape=bpy.data.objects.new("Long crimson royal cape",me); bpy.context.collection.objects.link(cape); remember(cape,"spine")
sol=cape.modifiers.new("Cape thickness","SOLIDIFY"); sol.thickness=.025
sub=cape.modifiers.new("Cape smooth folds","SUBSURF"); sub.levels=2
# Gold cape edge piping
for side in [-1,1]:
    curve_line("Cape gold edge",[(side*.25,.19,1.7),(side*.34,.21,1.15),(side*.52,.24,.12)],.012,gold2,"spine")
# Cape clasp and collar
uv("Cape clasp",(0,.15,1.72),(.12,.06,.09),gold,"spine")
uv("Cape clasp ruby",(0,.09,1.72),(.045,.025,.05),gem,"spine")

# Armature with articulated body bones
arm_data=bpy.data.armatures.new("Amir King Rig")
arm=bpy.data.objects.new("AMIR_KING_RIG",arm_data); bpy.context.collection.objects.link(arm)
bpy.context.view_layer.objects.active=arm; arm.select_set(True)
bpy.ops.object.mode_set(mode='EDIT')
bones={
"root":((0,0,0),(0,0,.85),None),
"spine":((0,0,.75),(0,0,1.78),"root"),
"head":((0,0,1.72),(0,0,2.5),"spine"),
}
for side in ["L","R"]:
    s=-1 if side=="L" else 1
    bones["upperarm_"+side]=((s*.28,0,1.68),(s*.51,0,1.34),"spine")
    bones["forearm_"+side]=((s*.51,0,1.34),(s*.58,0,1.08),"upperarm_"+side)
    bones["hand_"+side]=((s*.58,0,1.08),(s*.59,0,.91),"forearm_"+side)
    bones["shin_"+side]=((s*.19,0,.86),(s*.19,0,.18),"root")
for name,(head,tail,parent) in bones.items():
    b=arm_data.edit_bones.new(name); b.head=head; b.tail=tail
    if parent: b.parent=arm_data.edit_bones[parent]
bpy.ops.object.mode_set(mode='OBJECT')
# Rigid bone parenting keeps separate armor/clothing pieces stable and animatable
for bone, objects in parts.items():
    for obj in objects:
        obj.parent=arm
        obj.parent_type='BONE'
        obj.parent_bone=bone
        obj.matrix_parent_inverse=arm.matrix_world.inverted()

# Ground the character and set a clean presentation camera
bpy.ops.object.select_all(action='DESELECT')
for obj in bpy.context.scene.objects:
    if obj.type=='MESH' or obj.type=='CURVE': obj.select_set(True)
bpy.context.view_layer.objects.active=arm
# Export GLB next to this script
out_dir=os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.expanduser("~/Desktop")
out_path=os.path.join(out_dir,"amir_king.glb")
bpy.ops.export_scene.gltf(filepath=out_path, export_format='GLB', use_selection=False, export_animations=True)
print("AMIR EMPIRE character exported:", out_path)
