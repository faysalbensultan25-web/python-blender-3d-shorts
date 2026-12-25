import bpy
import math
import random

# ১. আগের সব অবজেক্ট মুছে ফেলা
bpy.ops.wm.read_factory_settings(use_empty=True)

scene = bpy.context.scene
scene.render.engine = 'BLENDER_EEVEE' # দ্রুত রেন্ডারের জন্য EEVEE ইঞ্জিন
scene.render.resolution_x = 1080
scene.render.resolution_y = 1920
scene.render.fps = 24
scene.frame_start = 1
scene.frame_end = 864 # ৩৬ সেকেন্ড * ২৪ FPS

# ২. আলো (Lighting) সেটআপ
bpy.ops.object.light_add(type='SUN', location=(10, -10, 20))
sun = bpy.context.active_object
sun.data.energy = 4.0

# ৩. ক্যামেরা সেটআপ (9:16 Shorts)
bpy.ops.object.camera_add(location=(0, -8, 2), rotation=(math.radians(85), 0, 0))
cam = bpy.context.active_object
scene.camera = cam

# ম্যাটেরিয়াল তৈরির হেল্পার ফাংশন
def make_mat(name, color, metallic=0.0):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = color
    bsdf.inputs["Metallic"].default_value = metallic
    return mat

gold_mat = make_mat("GoldCity", (1.0, 0.8, 0.1, 1.0), metallic=0.9)
sea_mat = make_mat("Sea", (0.0, 0.3, 0.8, 1.0))
heli_mat = make_mat("Heli", (0.8, 0.1, 0.1, 1.0), metallic=0.5)

# ৪. নিচে সমুদ্র ও সোনা-হীরার শহর তৈরি
bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 50, -20))
sea = bpy.context.active_object
sea.data.materials.append(sea_mat)

for i in range(40):
    x = random.uniform(-25, 25)
    y = random.uniform(10, 80)
    h = random.uniform(3, 15)
    bpy.ops.mesh.primitive_cube_add(size=2, location=(x, y, -20 + h/2))
    building = bpy.context.active_object
    building.scale = (1.5, 1.5, h/2)
    building.data.materials.append(gold_mat)

# ৫. হেলিকপ্টার ও ৩টি চরিত্র (দাদু, শেরু, বাচ্চা)
bpy.ops.mesh.primitive_cube_add(size=2, location=(0, 0, 1.5))
heli = bpy.context.active_object
heli.scale = (1.2, 2.5, 1.0)
heli.data.materials.append(heli_mat)

# হেলিকপ্টারের পাখা (Rotor)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 2.7))
rotor = bpy.context.active_object
rotor.scale = (4.0, 0.2, 0.05)

# পাখা ঘোরানোর অ্যানিমেশন
rotor.rotation_euler = (0, 0, 0)
rotor.keyframe_insert(data_path="rotation_euler", frame=1)
rotor.rotation_euler = (0, 0, math.radians(360 * 60))
rotor.keyframe_insert(data_path="rotation_euler", frame=864)

# ৬. ক্যামেরা অ্যানিমেশন (দৃশ্য ১: কথা বলা -> দৃশ্য ২: হেলিকপ্টারে উড়ে শহর দেখা)
# ফ্রেম ১-২৬০: ঘরের/সামনের ক্লোজআপ
cam.location = (0, -7, 1.8)
cam.rotation_euler = (math.radians(88), 0, 0)
cam.keyframe_insert(data_path="location", frame=1)
cam.keyframe_insert(data_path="rotation_euler", frame=260)

# ফ্রেম ৩০০-৮৬৪: আকাশে উঠে নিচের সোনার শহর দেখানো
cam.location = (0, -10, 8)
cam.rotation_euler = (math.radians(55), 0, 0)
cam.keyframe_insert(data_path="location", frame=320)
cam.keyframe_insert(data_path="rotation_euler", frame=320)

# ৭. আউটপুট সেটিংস
scene.render.filepath = "/tmp/frames/frame_"
scene.render.image_settings.file_format = 'PNG'
bpy.ops.render.render(animation=True)
