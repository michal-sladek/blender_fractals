bl_info = {
    "name": "Sierpinski Pyramid",
    "description": "Sierpinski Pyramid",
    "author": "Michal Sládek",
    "version": (1, 0, 0),
    "blender": (4, 0, 2),
    "location": "View3D > Add > Mesh > SierpinskiPyramid",
    "warning": "",
    "wiki_url": "",
    "category": "Add Mesh"
}


import bpy
import mathutils
import math

def createSierpinskiPyramid(size, level, location):
    # primitive case
    if level == 1:
        bpy.ops.mesh.primitive_cone_add(vertices = 4,
                                        depth = size,
                                        radius1 = size / math.sqrt(2),
                                        location = location,
                                        rotation = (0.0, 0.0, math.pi / 4))
        return bpy.context.object
    
    newSize = size / 2
    move    = - newSize / 2
    
    # define positions of the 5 sub-cones
    translations = [
        #=============== X ===============|=============== Y ===============|=============== Z ==========#
        (move + location[0] + 0,           move + location[1] + 0,           move + location[2] + 0      ),
        (move + location[0] + newSize,     move + location[1] + 0,           move + location[2] + 0      ),
        (move + location[0] + 0,           move + location[1] + newSize,     move + location[2] + 0      ),
        (move + location[0] + newSize,     move + location[1] + newSize,     move + location[2] + 0      ),
        (move + location[0] + newSize / 2, move + location[1] + newSize / 2, move + location[2] + newSize)
    ]
    # create the 5 sub-cone objects
    cones = []
    for i in range(5):
        cones.append(createSierpinskiPyramid(newSize, level - 1, translations[i]))

    # select all the newly created cones
    for cone in cones:
        cone.select_set(True)

    bpy.ops.object.join() # join all the cones together
    bpy.ops.object.mode_set(mode = 'EDIT', toggle = False) # switch to edit mode
    bpy.ops.mesh.remove_doubles() # selects all the vertices and basically does a merge by distance
    bpy.ops.object.mode_set(mode = 'OBJECT', toggle = False) # switch to object mode
    return bpy.context.object

class Sierpinski(bpy.types.Operator):
    bl_idname = "object.sierpinski"
    bl_label = "Sierpinski Pyramid"
    bl_options = {'REGISTER', 'UNDO'}
    
    # level of recursion
    level : bpy.props.IntProperty(
        name = 'Level', 
        description = 'Level of recursion, more than 7 is not recommended',
        default = 3, min = 1, max = 8, step = 1
    )
    
    # size of object
    size : bpy.props.FloatProperty(
        name = 'Size',
        description = 'Size of object',
        default = 2
    )
    
    def execute(self, context):
        obj = createSierpinskiPyramid(self.size, self.level, bpy.context.scene.cursor.location)
        
        # renames the result object and sets its origin to 3D cursor
        obj.select_set(True)
        obj.name = "Sierpinski Pyramid"
        bpy.ops.object.origin_set(type = 'ORIGIN_CURSOR')
        
        return {'FINISHED'}

classes = [Sierpinski]

def menu_func(self, context):
    self.layout.operator(Sierpinski.bl_idname)
    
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