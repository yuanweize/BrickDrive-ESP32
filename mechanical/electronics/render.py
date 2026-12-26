"""Render original route concept, not exact set or product imagery."""
import bpy
from pathlib import Path
from mathutils import Vector
p=Path(__file__).resolve().parent
bpy.ops.wm.open_mainfile(filepath=str(p/'harness-concept.blend'))
scene=bpy.context.scene
bpy.ops.object.camera_add(location=(180,-230,185))
cam=bpy.context.object;cam.rotation_euler=(Vector((-5,0,42))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO';cam.data.ortho_scale=215;scene.camera=cam
scene.render.engine='BLENDER_WORKBENCH';scene.render.resolution_x=1500;scene.render.resolution_y=1000;scene.render.resolution_percentage=100
sh=scene.display.shading;sh.light='STUDIO';sh.studiolight_rotate_z=0.3;sh.color_type='MATERIAL';sh.show_shadows=True;sh.show_cavity=True;sh.cavity_type='BOTH';sh.background_type='WORLD';scene.world.color=(0.045,.055,.07)
scene.render.filepath=str(p/'harness-render.png')
bpy.ops.render.render(write_still=True)
