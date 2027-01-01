# Blender: ejercicio de pelota que rebota con claves de ubicación y escala.
import bpy, math
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
s=bpy.context.scene; s.frame_start=1; s.frame_end=72; s.render.fps=24
bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=0.7, location=(0,0,0.7)); ball=bpy.context.object; ball.name='Pelota'
for f,z,scale in [(1,5,1),(13,.7,1),(19,2.4,.95),(25,.7,1),(29,1.35,.97),(33,.7,1),(36,1,.98),(39,.7,1),(72,.7,1)]:
    ball.location.z=z; ball.scale=(scale,scale,1/scale if scale!=1 else 1); ball.keyframe_insert(data_path='location',frame=f); ball.keyframe_insert(data_path='scale',frame=f)
# Suaviza el movimiento para explorar el Graph Editor y cambiarlo a mano.
try:
    for fc in ball.animation_data.action.fcurves:
        for k in fc.keyframe_points: k.interpolation='BEZIER'
except (AttributeError, RuntimeError):
    pass
bpy.ops.mesh.primitive_plane_add(size=12); floor=bpy.context.object; floor.name='Suelo'
bpy.ops.object.camera_add(location=(8,-13,7)); cam=bpy.context.object; cam.rotation_euler=(math.radians(65),0,math.radians(30)); s.camera=cam
bpy.ops.object.light_add(type='AREA', location=(0,-2,7)); bpy.context.object.data.energy=1200
s.render.resolution_x=960; s.render.resolution_y=540; s.render.resolution_percentage=100
s.frame_set(1); print('Escena lista. Reproduce con Espacio y modifica claves/curvas.')
