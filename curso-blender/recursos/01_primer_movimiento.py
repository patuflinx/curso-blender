# Blender: primera animación de un objeto. Funciona en Blender 3.x–5.x.
import bpy
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
scene=bpy.context.scene; scene.frame_start=1; scene.frame_end=48; scene.render.fps=24
bpy.ops.mesh.primitive_cube_add(size=1, location=(-3,0,0.5)); cube=bpy.context.object; cube.name='Cubo animado'
cube.location.x=-3; cube.keyframe_insert(data_path='location', frame=1)
cube.location.x=3; cube.keyframe_insert(data_path='location', frame=48)
# Interpolación lineal para ver movimiento constante.
try:
    for fc in cube.animation_data.action.fcurves:
        for key in fc.keyframe_points: key.interpolation='LINEAR'
except (AttributeError, RuntimeError):
    pass
bpy.ops.object.camera_add(location=(0,-10,5), rotation=(1.15,0,0))
scene.camera=bpy.context.object; scene.camera.data.lens=50
bpy.ops.object.light_add(type='AREA', location=(0,-4,7)); bpy.context.object.data.energy=900
scene.render.engine = 'BLENDER_EEVEE_NEXT' if bpy.app.version >= (4, 2, 0) else 'BLENDER_EEVEE'
scene.render.resolution_x=960; scene.render.resolution_y=540; scene.render.resolution_percentage=100
scene.frame_set(1)
print('Listo: reproduce con Espacio. Guarda como primer_movimiento.blend.')
