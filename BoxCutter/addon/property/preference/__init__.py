import bpy

from bpy.utils import register_class, unregister_class
from bpy.types import AddonPreferences
from bpy.props import *

from . import behavior, color, display, expand, keymap, shape, snap

from .... utility import addon
from ... property.utility import names


class bc(AddonPreferences):
    bl_idname = addon.name

    debug: BoolProperty(
        name = '调试',
        description = '在控制台输出详细错误信息',
        default = True)

    settings: EnumProperty(
        name = '设置',
        description = '显示的设置',
        items = [
            ('BEHAVIOR', '行为', ''),
            ('COLOR', '颜色', ''),
            ('DISPLAY', '显示', ''),
            ('SHAPE', '形状', ''),
            ('KEYMAP', '输入', '')],
        default = 'BEHAVIOR')

    # TODO: add update handler to gizmo toggles that calls gizmo ot
    grid_gizmo: BoolProperty(
        name = names['grid_gizmo'],
        description = '显示网格 控件',
        default = False)

    cursor: BoolProperty(
        name = names['cursor'],
        description = '显示光标 控件',
        default = False)

    transform_gizmo: BoolProperty(
        name = names['transform_gizmo'],
        description = '显示变换 控件',
        default = False)

    axis: EnumProperty(
        name = '轴向',
        description = '要使用的轴',
        items = [
            ('X', 'X', ''),
            ('Y', 'Y', ''),
            ('Z', 'Z', '')],
        default = 'Z')

    surface: EnumProperty(
        name = '绘制表面',
        description = '绘制表面',
        items = [
            ('OBJECT', '物体', '\n 根据鼠标下方的物体表面对齐绘制平面。', 'OBJECT_DATA', 0),
            ('VIEW', '视图', '\n 对齐当前视图。切刀将使用投影方式，支持只有边的二维轮廓。', 'LOCKVIEW_ON', 1),
            ('CURSOR', '游标', '\n 沿 3D 游标的方向绘制，可配合网格控件使用。', 'PIVOT_CURSOR', 2),
            ('WORLD', '世界', '\n 将绘制平面对齐到世界坐标轴。可用于在原点附近创建形状。', 'WORLD', 3)],
        default = 'OBJECT')

    behavior: PointerProperty(type=behavior.bc)
    color: PointerProperty(type=color.bc)
    display: PointerProperty(type=display.bc)
    keymap: PointerProperty(type=keymap.bc)
    expand: PointerProperty(type=expand.bc)
    shape: PointerProperty(type=shape.bc)
    snap: PointerProperty(type=snap.bc)


    def draw(self, context):
        layout = self.layout

        column = layout.column(align=True)
        row = column.row(align=True)
        row.prop(self, 'settings', expand=True)

        box = column.box()
        globals()[self.settings.lower()].draw(self, context, box)

        column.separator()

        row = column.row(align=True)
        row.alignment = 'RIGHT'

        sub = row.row()
        sub.alignment = 'RIGHT'
        sub.active = self.debug
        sub.prop(self, 'debug', text='调试', toggle=True, emboss=False)

        row.prop(self, 'debug', text='')
        row.separator()


classes = (
    behavior.helper_expand,
    behavior.bc_helper,
    behavior.bc,
    color.bc,
    display.bc,
    keymap.shift_operations,
    keymap.bc,
    expand.bc,
    shape.bc,
    snap.bc,
    bc)


def init_recent_sort_char():
    from .... utility import modifier
    from . utility import update

    def _init_recent_sort_char():
        if not bpy.context:
            return 0.1

        preference = addon.preference()

        for option in dir(preference.behavior):
            if not option.endswith('_char'):
                continue

            update.recent_sort_char[option] = getattr(preference.behavior, option)
            flag = option.replace('sort_', '').replace('_char', '')
            if flag == 'char':
                flag = 'sort'

            if flag == 'lock_above':
                flag = 'lock_below'

            elif flag == 'lock_below':
                flag = 'lock_above'

            flag += '_flag'
            setattr(modifier, flag, getattr(preference.behavior, option))

        return

    bpy.app.timers.register(_init_recent_sort_char, first_interval=0.1)


def register():
    init_recent_sort_char()

    for cls in classes:
        register_class(cls)


def unregister():
    for cls in classes:
        unregister_class(cls)
