import blenderproc as bproc
import numpy as np
import bpy

bproc.init()

def arrayCreator(no_of_chips:int, target, spread_direction:list = [0, 2.0, 0]): 

    array_mod = target.apply_modifier("ARRAY")
    array_mod.count = no_of_chips # Number of targte models next to each other

    array_mod.use_relative_offset = True 
    # 1.0 displacement means the models are touching, 2.0 means targets have the distance of 1 target between them
    array_mod.relative_offset_displace = spread_direction

    bpy.context.view_layer.objects.active = target.blender_obj
    bpy.ops.object.modifier_apply(modifier=array_mod.name)

def aoiDefiner():

    # get every mesh object in the file
    meshes = [obj for obj in bpy.data.objects if obj.type == 'MESH']

    for m in meshes:

        if len(m.data.vertices) == 4 and m.name != 's_catcher' and not m.name.lower.includes('google'):
            print(m.name)
        
        return


def main():
    obj = bproc.loader.load_obj("MML.obj")[0]
    background = bproc.loader.load_obj("plane.obj")[0]

    poi = bproc.object.compute_poi([obj]) # I think this is the center of the vehicle
    obj.set_location(np.random.uniform([-5, -5, 0], [5, 5, 0]))
    obj.set_rotation_euler([0, 0, np.random.uniform(0, 2*np.pi)])

    cam_pose = bproc.math.build_transformation_mat([0, 0, 100], [0, 0, 0])
    bproc.camera.add_camera_pose(cam_pose)

    data = bproc.renderer.render()
    seg_data = bproc.renderer.render_segmentation(map_by="class")

