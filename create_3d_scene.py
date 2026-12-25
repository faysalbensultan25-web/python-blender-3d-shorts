import bpy
import math
import random

# ১. আগের সব অবজেক্ট মুছে ফেলা
bpy.ops.wm.read_factory_settings(use_empty=True)

scene = bpy.context.scene
# দ্রুত CPU রেন্ডারের জন্য WORKBENCH ইঞ্জিন (GPU ছাড়া সবচেয়ে দ্রুত)
scene.render.engine = 'BLENDER_WORKBENCH'
scene.display.shading.light = 'STUDIO'
scene.display.shading.color_type = 'OBJECT'

scene.render.resolution_x = 720
scene.render.resolution_y = 1280
scene.render.fps = 24
scene.frame_start = 1
scene.frame_end = 864 # ৩৬ সেকেন্ড * ২৪ FPS

# ২. ক্যামেরা সেটআপ (9:16 Shorts)
bpy.ops.object.camera_add(location=(0, -8, 2), rotation=(math.radians(85), 0, 0))
cam = bpy.context.active_object
scene.camera = cam

# ৩. নিচে সমুদ্র ও সোনা-হীরার শহর তৈরি
bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 50, -20))
sea = bpy.context.active_object
sea.color = (0.0, 0.3, 0.8, 1.0) # নীল সমুদ্র

for i in range(35):
    x = random.uniform(-25, 25)
    y = random.uniform(10, 80)
    h = random.uniform(3, 15)
    bpy.ops.mesh.primitive_cube_add(size=2, location=(x, y, -20 + h/2))
    building = bpy.context.active_object
    building.scale = (1.5, 1.5, h/2)
    building.color = (1.0, 0.8, 0.1, 1.0) # সোনালী শহর

# ৪. হেলিকপ্টার ও পাখা তৈরি
bpy.ops.mesh.primitive_cube_add(size=2, location=(0, 0, 1.5))
heli = bpy.context.active_object
heli.scale = (1.2, 2.5, 1.0)
heli.color = (0.8, 0.1, 0.1, 1.0) # লাল হেলিকপ্টার

bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 2.7))
rotor = bpy.context.active_object
rotor.scale = (4.0, 0.2, 0.05)
rotor.color = (0.2, 0.2, 0.2, 1.0)

# পাখা ঘোরানোর অ্যানিমেশন
rotor.rotation_euler = (0, 0, 0)
rotor.keyframe_insert(data_path="rotation_euler", frame=1)
rotor.rotation_euler = (0, 0, math.radians(360 * 60))
rotor.keyframe_insert(data_path="rotation_euler", frame=864)

# ৫. ক্যামেরা অ্যানিমেশন
cam.location = (0, -7, 1.8)
cam.rotation_euler = (math.radians(88), 0, 0)
cam.keyframe_insert(data_path="location", frame=1)
cam.keyframe_insert(data_path="rotation_euler", frame=260)

cam.location = (0, -10, 8)
cam.rotation_euler = (math.radians(55), 0, 0)
cam.keyframe_insert(data_path="location", frame=320)
cam.keyframe_insert(data_path="rotation_euler", frame=320)

# ৬. আউটপুট সেটিংস
scene.render.filepath = "/tmp/frames/frame_"
scene.render.image_settings.file_format = 'PNG'
bpy.ops.render.render(animation=True)
