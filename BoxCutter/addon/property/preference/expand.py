import bpy

from bpy.types import PropertyGroup
from bpy.props import BoolProperty


class bc(PropertyGroup):

    shape: BoolProperty(
        name = '扩展形状',
        default = False)

    display: BoolProperty(
        name = '扩展显示',
        default = False)

    input: BoolProperty(
        name = '扩展输入',
        default = False)

    behavior: BoolProperty(
        name = '扩展行为',
        default = False)

    behavior_modifier: BoolProperty(
        name = '扩展行为修改器',
        default = False)

    behavior_shape: BoolProperty(
        name = '扩展行为形状',
        default = False)

    color_mode: BoolProperty(
        name = '扩展颜色模式',
        default = False)

    color_shape: BoolProperty(
        name = '扩展颜色形状',
        default = False)

    color_widget: BoolProperty(
        name = '扩展颜色小部件',
        default = False)

    display_shape: BoolProperty(
        name = '扩展显示形状',
        default = False)

    display_widget: BoolProperty(
        name = '扩展显示小部件',
        default = False)

    display_tool_interface: BoolProperty(
        name = '扩展显示工具界面',
        default = False)

    display_tool_interface_decorations: BoolProperty(
        name = '扩展显示工具界面装饰',
        default = False)

    shape_transforms: BoolProperty(
        name = '扩展形状转换',
        default = False)

    shape_geometry: BoolProperty(
        name = '扩展形状几何',
        default = False)

    # input_bindings: BoolProperty(
    #     name = 'Expand Input Bindings',
    #     default = False)

    input_behavior: BoolProperty(
        name = '扩展输入行为',
        default = False)

    input_behavior_mouse: BoolProperty(
        name = '扩展输入行为鼠标',
        default = False)

    input_behavior_keyboard: BoolProperty(
        name = '扩展输入行为键盘',
        default = False)

    hops: BoolProperty(
        name = '扩展 HardOps',
        default = False)

    collection: BoolProperty(
        name = '扩展集合',
        default = False)
