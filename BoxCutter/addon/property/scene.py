import bpy

from bpy.types import PropertyGroup, Object, Collection
from bpy.props import *
from mathutils import Matrix

from . import last, snap
from . utility import update
from .. import toolbar


def custom_object(option, obj):
    return obj.type in {'MESH', 'FONT', 'CURVE'}


# TODO: move scene cleanup related logic from data.clean
def cleanup(self, _):
    if self.running:
        return

    option.operator = toolbar.option()


def q_bevel(self, context):
    if not self.running:
        return

    from .. operator.shape.utility.modal import bevel
    from ... utility import addon
    preference = addon.preference()

    # bc.q_back_only = event.shift and bc.q_bevel
    self.shape.data.bc.q_beveled = self.q_bevel

    for mod in self.shape.modifiers:
        if mod.type == 'BEVEL':
            if mod.name.startswith('Bevel'):
                preference.shape['bevel_segments'] = mod.segments

            self.shape.modifiers.remove(mod)

    last = preference.shape['bevel_segments']
    preference.shape['front_bevel_segments'] = last
    preference.shape['quad_bevel_segments'] = last

    last = self.operator.last['modifier']['bevel_width']
    self.operator.last['modifier']['quad_bevel_width'] = last
    self.operator.last['modifier']['front_bevel_width'] = last

    bevel.shape(self.operator, context, False)


class option(PropertyGroup):
    operator = None
    shader = None
    extract_matrix = None

    repeat_data = {
        'lattice_deform' : [],
        'modifiers' : [],
        'array' : False,
        'array_circle': False,
        'bevel' : False,
        'solidify' : False,
        'last_depth' : 0.0,
        'ngon_fit' : False,
        'shape_type' : 'BOX',
        'wedge_points' : [],
        'taper' : 1,
        'delta_matrix' : Matrix(),
        'vertex_groups' : [],
        'inverted_extrude' :  False,
        'clamp_extrude' : True,
        'flipped_normals' : False,
        'flip_x' : False,
        'flip_y' : False,
        'flip_z' : False,
        'proportional_draw' : False,

        'geo_indices' : {
            'top_edge' : [],
            'mid_edge' : [],
            'bot_edge' : [],
            'top_face' : [],
            'bot_face' : []},
    }

    running: BoolProperty(update=cleanup)
    q_back_only: BoolProperty()
    location: FloatVectorProperty()
    mirror_axis: IntVectorProperty(default=(0, 0, 0))
    mirror_axis_flip: IntVectorProperty(default=(0, 0, 0))
    stored_collection: PointerProperty(type=Collection)
    stored_shape: PointerProperty(type=Object)
    rotated_inside: IntProperty()
    wedge_point: IntProperty()
    wedge_point_delta: IntProperty()
    wedge_slim: BoolProperty()
    flip: BoolProperty()
    snap_type: StringProperty()
    extract_name: StringProperty()

    axis: EnumProperty(
        items = [
            ('NONE', '无', '使用默认行为'),
            ('X', 'X', '操作快捷键 X'),
            ('Y', 'Y', '操作快捷键 Y'),
            ('Z', 'Z', '操作快捷键 Z')],
        default = 'NONE')

    start_operation: EnumProperty(
        name = '起始操作',
        description = '\n',
        update = update.change_start_operation,
        items = [
            ('NONE', '默认', '\n 操作快捷键 TAB', 'LOCKED', 0),
            ('SOLIDIFY', '实体化', '\n 按 T 调整厚度或移除实体化，按 1、2、3 切换偏移方式。', 'MOD_SOLIDIFY', 1),
            ('MIRROR', '镜像', '\n Modal Shortcut: 1, 2, 3\n\n Press 1, 2, 3 for axis X, Y, Z\n Shift + 1, 2, or 3 to flip 轴', 'MOD_MIRROR', 2),
            ('ARRAY', '阵列', '\n 按 V 切换阵列模式，按 X、Y、Z 切换轴向，按 Shift + R 重置间距。', 'MOD_ARRAY', 3),
            ('BEVEL', '倒角', '\n 按 B 添加或移除倒角，按 Q 切换背面倒角。', 'MOD_BEVEL', 4)],
      default = 'NONE')

    original_active: PointerProperty(type=Object)
    lattice: PointerProperty(type=Object)
    slice: PointerProperty(type=Object)
    inset: PointerProperty(type=Object)
    bevel: PointerProperty(type=Object)
    plane: PointerProperty(type=Object)
    empty: PointerProperty(type=Object)

    snap: PointerProperty(type=snap.option)
    last: PointerProperty(type=last.option)

    collection: PointerProperty(
        name = '集合',
        description = '\n 新建切割体存入此集合，默认为 Cutters。',
        # update = update.store_collection,
        type = Collection)

    shape: PointerProperty(
        name = '形状',
        description = '\n 形状对象',
        poll = custom_object,
        update = update.store_shape,
        type = Object)

    recall_collection: PointerProperty(
        name = '回忆集合',
        description = '\n 回忆对象的集合',
        #update = update.store_collection,
        type = Collection)

    bevel_front_face: BoolProperty(
        name = '正面倒角',
        description = '\n 倒角形状的前面',
        default = False)

    q_bevel: BoolProperty(
        name = '倒角后面',
        description = '\n 倒角形状的后面',
        update = q_bevel,
        default = False)
