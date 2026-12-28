# import time
# import traceback
# import sys

import bpy
import bmesh

from mathutils import Vector #, Matrix
from bpy.types import Operator, Object
from bpy.props import *

# from ... utility.shape import modifier
# from ... utility import shape, shader, data, lattice, mesh
# # from .. utility import shape, shader, data, lattice, mesh, modifier
from .. utility.change import last
# from .... sound import time_code
from .... import icon, toolbar
from .... property import new
# from .. utility import tool, addon, object, ray, timed, method_handler, view3d
# from .. utility import addon, object
from ..... utility import method_handler, addon, modifier
# from ..... __init__ import bl_info
# from ... utility import tracked_events, tracked_states
from .. utility import tracked_events, tracked_states, dimensions
from .. utility.modal import refresh


from . import invoke, modal, execute, cancel


description = { #TODO: move other shape releated descriptions here, needs to be a nested dict i.e.
                    # description['mode']['CUT']
                #TODO: move to property operator draw
    'CUT': '切割（X）\n从所选物体中减去切割体。按 Tab 编辑形状，确认时按住 Shift 保留可调整的切割体。',
    'SLICE': '切片（X）\n沿切割体拆分网格，保留切出的部分。按 Tab 编辑形状。',
    'INTERSECT': '交集（连按两次 X）\n只保留所选物体与切割体重叠的部分。',
    'INSET': '内插（I）\n结合布尔和实体化创建内插区域。按 T 调整厚度，按 Tab 编辑形状。',
    'JOIN': '并集（J）\n将绘制的形状与所选网格合并。支持编辑模式。',
    'KNIFE': '切刀（K 或 Ctrl + X）\n在实际网格上切出边。对齐视图时使用切刀投影，支持仅包含边的二维轮廓。\n ',
    'EXTRACT': '提取（Y）\n从实时布尔运算中提取网格，作为新的自定义切割体。未应用的变换可能影响结果。',
    'MAKE': '创建（A）\n创建独立物体，不执行布尔运算。',
    }


def change_operation(op, context):
    bc = context.scene.bc

    in_operation = op.operation in {'ARRAY', 'SOLIDIFY', 'BEVEL', 'MIRROR'}

    if in_operation and op.operation != bc.start_operation:
        bc.start_operation = op.operation

    elif not in_operation and bc.start_operation != 'NONE':
        bc.property_unset("start_operation")

    context.workspace.tools.update()


def get_view_align(_):
    return addon.preference().surface == 'VIEW'


previous_surface = 'OBJECT'
def set_view_align(_, value):
    global previous_surface

    preference = addon.preference()

    if value:
        if preference.surface != 'VIEW' and preference.surface != previous_surface:
            previous_surface = preference.surface
        preference.surface = 'VIEW'

    elif preference.surface == 'VIEW':
        preference.surface = previous_surface


def get_knife_mode(op):
    return op.mode == 'KNIFE'


previous_mode = 'CUT'
def set_knife_mode(op, value):
    global previous_mode

    if value:
        if op.mode != 'KNIFE' and op.mode != previous_mode:
            previous_mode = op.mode
        op.mode = 'KNIFE'

    elif op.mode == 'KNIFE':
        op.mode = previous_mode
    # op.mode = 'KNIFE' if value else 'CUT'



class BC_OT_shape_draw(Operator):
    bl_idname = 'bc.shape_draw'
    bl_label = 'BoxCutter'
    bl_description = toolbar.description
    bl_options = {'UNDO'}

    exit: bool = False

    tool = None

    cancelled: bool = False
    alt_skip: bool = False
    alt: bool = False
    ctrl: bool = False
    shift: bool = False
    lmb: bool = False
    mmb: bool = False
    rmb: bool = False
    alt_lock: bool = False
    click_count: int = 0
    original_selected: list = []
    original_visible: list = []
    allow_menu: bool = False

    last: dict = last
    datablock: dict = new.datablock
    ray: dict = new.ray_cast
    start: dict = new.start
    geo: dict = new.geo
    mouse: dict = new.mouse
    view3d: dict = new.view3d
    plane_checks: int = 0
    prior_to_shift: str = 'NONE'

    draw_vert = None
    draw_dot_index: int = 0
    bounds: list = []

    mouse: Vector = (0, 0)
    init_mouse: Vector = (0, 0)
    tweak: bool = False
    track: int = 0
    angle: int = 1

    orthographic: bool = False
    auto_ortho: bool = False

    extruded: bool = False
    mirrored: bool = False

    lazorcut: bool = False
    lazorcut_performed: bool = False
    show_shape: bool = False
    expand_offset: int = 0
    add_point: bool = False
    add_point_lock: bool = False
    move_lock: bool = False

    flip: bool = False
    flip_z: bool = False
    translated: bool = False
    rotated: bool = False
    scaled: bool = False
    segment_state: bool = False
    width_state: bool = False
    wires_displayed: bool = False
    inverted_extrude: bool = False

    snap: BoolProperty(default=False)
    modified: BoolProperty()

    material: str = ''
    existing: dict = {}

    active_only: BoolProperty(
        name = '仅活动物体',
        description = '仅切割活动对象并对齐所选',
        default = False)

    mode: EnumProperty(
        name = '模式',
        # description = 'Mode',
        update = toolbar.change_mode,
        items = [
            ('CUT', '切割', description['CUT'], icon.id('red'), 0),
            ('SLICE', '切片', description['SLICE'], icon.id('yellow'), 1),
            ('INTERSECT', '交集', description['INTERSECT'], icon.id('orange'), 3),
            ('INSET', '内插', description['INSET'], icon.id('purple'), 4),
            ('JOIN', '并集', description['JOIN'], icon.id('green'), 5),
            ('KNIFE', '切刀', description['KNIFE'], icon.id('blue'), 6),
            ('EXTRACT', '提取', description['EXTRACT'], icon.id('black'), 7),
            ('MAKE', '创建', description['MAKE'], icon.id('grey'), 8)],
        default = 'CUT')

    shape_type: EnumProperty(
        name = '形状类型',
        # description = 'Shape',
        update = toolbar.change_mode_behavior,
        items = [
            ('CIRCLE', '圆形', '圆形：默认从中心向外绘制。\n\n'
                                , 'MESH_CIRCLE', 0),
            ('BOX', '矩形', '矩形：从角点开始拖动，按句点键切换起点。\n\n'
                                , 'MESH_PLANE', 1),
            ('NGON', '多边形', '依次单击确定多边形顶点，按 C 在闭合与开放轮廓之间切换。'
                                , 'MOD_SIMPLIFY', 2),
            ('CUSTOM', '自定义', '使用自定义网格绘制。可在工具选项中指定网格，或选中网格后按 C。未指定时使用 BoxCutter 标志。\n\n'
                                , 'FILE_NEW', 3)],
        default = 'BOX')

    operation: EnumProperty(
        name = '操作',
        # description = 'Modal Operation',
        update = change_operation,
        items = [
            ('NONE', '默认', '\n 操作快捷键 TAB', 'LOCKED', 0),
            ('DRAW', '绘制', '\n 操作快捷键 D', 'GREASEPENCIL', 1),
            ('EXTRUDE', '挤出', '\n 操作快捷键 E', 'ORIENTATION_NORMAL', 2),
            ('OFFSET', '偏移', '\n 操作快捷键 O', 'MOD_OFFSET', 3),
            ('MOVE', '移动', '操作快捷键 G', 'RESTRICT_SELECT_ON', 4),
            ('ROTATE', '旋转', '操作快捷键 R', 'DRIVER_ROTATIONAL_DIFFERENCE', 5),
            ('SCALE', '缩放', '操作快捷键 S', 'FULLSCREEN_EXIT', 6),
            ('ARRAY', '阵列', '\n 按 V 切换阵列模式，按 X、Y、Z 切换轴向，按 Shift + R 重置间距。', 'MOD_ARRAY', 7),
            ('SOLIDIFY', '实体化', '\n 按 T 调整厚度或移除实体化，按 1、2、3 切换偏移方式。', 'MOD_SOLIDIFY', 8),
            ('BEVEL', '倒角', '\n 按 B 添加或移除倒角，按 Q 切换背面倒角。', 'MOD_BEVEL', 9),
            ('MIRROR', '镜像', '\n Modal Shortcut: 1, 2, 3\n\n Press 1, 2, 3 for axis X, Y, Z\n Shift + 1, 2, or 3 to flip 轴', 'MOD_MIRROR', 10),
            ('DISPLACE', '置换', '', 'MOD_DISPLACE', 11),
            ('TAPER', '锥化', '', 'FULLSCREEN_ENTER', 12),
            ('GRID', '网格', '', 'MOD_LATTICE', 13)],
        default = 'NONE')

    behavior: EnumProperty(
        name = '行为',
        # description = '\n Behavior',
        items = [
            ('DESTRUCTIVE', '破坏性', '\n 应用修改器，直接修改网格'),
            ('NONDESTRUCTIVE', '非破坏性', '\n 保留修改器，方便后续调整')],
        default = 'NONDESTRUCTIVE')

    origin: EnumProperty(
        name = '绘制起点',
        # description = '\n Shape Origin',
        items = [
            ('CORNER', '角点', '\n 从角点绘制。按句点键切换起点。\n\n', 'SNAP_PERPENDICULAR', 0),
            ('CENTER', '中心', '\n 从中心绘制。按句点键切换起点。\n\n', 'SNAP_FACE_CENTER', 1)],
        default = 'CORNER')

    # TODO: share description with surface enum view align
    align_to_view: BoolProperty(
        name = '对齐视图',
        description = '\n 按当前视图对齐，忽略物体表面方向并禁用网格吸附点。切刀将使用投影方式。',
        get = get_view_align,
        set = set_view_align)

    knife: BoolProperty(
        name = '切刀',
        description = description['KNIFE'],
        get = get_knife_mode,
        set = set_knife_mode)

    live: BoolProperty(
        name = '实时预览',
        description = '\n 绘制过程中实时预览布尔结果。关闭后在确认时才显示切割结果。',
        default = True)

    repeat: BoolProperty(
        name = '重复',
        description = '\n 重复上一个创建的形状',
        default = False)


    def invoke(self, context, event):
        return method_handler(
            method=self._invoke,
            arguments=(context, event),
            exit_method=self._cancel,
            exit_arguments =(context, ))


    def _invoke(self, context, event):
        return invoke.operator(self, context, event)


    def modal(self, context, event):
        return method_handler(
            method=self._modal,
            arguments=(context, event),
            exit_method=self._cancel,
            exit_arguments =(context, ))


    def _modal(self, context, event):
        return modal.method(self, context, event)


    def execute(self, context):
        return execute.operator(self, context)


    def cancel(self, context):
        self._cancel(context)

    def _cancel(self, context):
        return cancel.operator(self, context)


    def update(self):
        preference = addon.preference()
        bc = bpy.context.scene.bc

        # self.shader.update_handler(self, bpy.context)
        # self.widgets.update_handler(self, bpy.context)

        tracked_events.mouse = self.mouse
        tracked_events.lmb = self.lmb
        tracked_events.mmb = self.mmb
        tracked_events.rmb = self.rmb
        tracked_events.ctrl = self.ctrl
        tracked_events.alt = self.alt
        tracked_events.shift = self.shift

        tracked_states.running = bc.running

        tracked_states.draw_dot_index = self.draw_dot_index

        tracked_states.mode = self.mode
        tracked_states.operation = self.operation
        tracked_states.shape_type = self.shape_type
        tracked_states.origin = self.origin
        tracked_states.rotated = self.rotated
        tracked_states.scaled = self.scaled
        tracked_states.cancelled = self.cancelled
        tracked_states.lazorcut = self.lazorcut

        if self.lmb and self.rmb:
            tracked_states.rmb_lock = True

        elif not self.lmb and tracked_states.rmb_lock:
            tracked_states.rmb_lock = False

        tracked_states.modified = self.modified
        tracked_states.bounds = self.bounds

        if bc.lattice:
            tracked_states.thin = dimensions()[2] <= preference.shape.offset

        tracked_states.extruded = self.extruded

        tracked_states.active_only = self.active_only
