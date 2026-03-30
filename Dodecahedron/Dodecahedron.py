bl_info = {
    "name": "Dodecahedron",
    "description": "Dodecahedron",
    "author": "Michal Sládek",
    "version": (1, 0, 0),
    "blender": (4, 0, 2),
    "location": "View3D > Add > Mesh > Dodecahedron",
    "warning": "",
    "wiki_url": "",
    "category": "Add Mesh"
}


import bpy
import mathutils
import math

SIZE_MULTIPLIER = 0.381966 # size multiplier for sub-dodecahedrons

def createDodecahedronObject(size, location):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions = 1,
                                          enter_editmode = False,
                                          align = 'WORLD',
                                          location = location,
                                          radius = size)
    
    bpy.ops.object.mode_set(mode = 'EDIT', toggle = False) # switch to edit mode
    bpy.ops.mesh.bevel(offset = 0.301914 * size, offset_pct = 0, affect = 'EDGES')
    bpy.ops.mesh.remove_doubles(threshold = 0.0201 * size) # merge vertices by distance
    bpy.ops.object.mode_set(mode = 'OBJECT', toggle = False) # switch to object mode
    
    return bpy.context.object

def createDodecahedronFractal(size, level, location):
    # primitive case
    if level == 1:
        createDodecahedronObject(size, location)
        return bpy.context.object
    
    newSize = size * SIZE_MULTIPLIER
    
    obj = createDodecahedronObject(size - newSize, location)
    
    dodecahedrons = []
    for vert in bpy.data.objects[obj.name].data.vertices:
        dodecahedrons.append(createDodecahedronFractal(newSize,
                                                       level - 1,
                                                       location + vert.co))

    bpy.ops.object.select_all(action = 'DESELECT')
    bpy.data.objects[obj.name].select_set(True)
    bpy.ops.object.delete()
    
    # select all the newly created dodecahedrons
    for dodecahedron in dodecahedrons:
        dodecahedron.select_set(True)

    bpy.ops.object.join() # join all the cones together
    bpy.ops.object.mode_set(mode = 'EDIT', toggle = False) # switch to edit mode
    bpy.ops.mesh.remove_doubles(threshold = 0.01 * size) # merge vertices by distance
    bpy.ops.object.mode_set(mode = 'OBJECT', toggle = False) # switch to object mode
    return bpy.context.object


class Dodecahedron(bpy.types.Operator):
    bl_idname = "object.dodecahedron"
    bl_label = "Dodecahedron"
    bl_options = {'REGISTER', 'UNDO'}
    
    # level of recursion
    level : bpy.props.IntProperty(
        name = 'Level', 
        description = 'Level of recursion, more than 4 is not recommended',
        default = 3, min = 1, max = 5, step = 1
    )
    
    # size of object
    size : bpy.props.FloatProperty(
        name = 'Size',
        description = 'Size of object',
        default = 1
    )
    
    def execute(self, context):
        obj = createDodecahedronFractal(self.size,
                                        self.level,
                                        bpy.context.scene.cursor.location)
                                        
        # renames the result object and sets its origin to 3D cursor
        obj.select_set(True)
        obj.name = "Dodecahedron"
        bpy.ops.object.origin_set(type = 'ORIGIN_CURSOR')
        print("done")
        return {'FINISHED'}

classes = [Dodecahedron]

def menu_func(self, context):
    self.layout.operator(Dodecahedron.bl_idname)
    
def register():
    from bpy.utils import register_class
    for cls in classes:
        register_class(cls)     
    bpy.types.VIEW3D_MT_mesh_add.append(menu_func)    
    
def unregister():
    from bpy.utils import unregister_class
    for cls in classes.reverse():
        unregister_class(cls)
    
if __name__ == "__main__":
    register()        