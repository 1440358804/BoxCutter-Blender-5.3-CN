import bpy

from bpy.types import PropertyGroup
from bpy.props import StringProperty, BoolProperty, IntProperty, EnumProperty

from . utility import update, label_split, label_row, header, extra_space_prefix
from ... property.utility import names
from ... sound import time_code

from ... operator.shape.utility import tracked_states


def update_shader(self, context):
    tracked_states.shader_batch = True

class bc(PropertyGroup):
    tab: StringProperty(
        name = names['tab'],
        description = '\n Tab 显示 BoxCutter',
        update = update.tab,
        default = 'BoxCutter')

    simple_topbar: BoolProperty(
        name = names['simple_topbar'],
        description = '\n 以更简单的状态显示顶部栏',
        update = update.simple_topbar,
        default = True)

    simple_helper: BoolProperty(
        name = names['simple_helper'],
        description = '\n 以更简单的状态显示助手',
        default = False)

    override_headers: BoolProperty(
        name = names['override_headers'],
        description = '\n 当 bc 或 hops 激活时显示自定义标题（如果遇到问题，请禁用）',
        default = True)

    snap: BoolProperty(
        name = names['snap'],
        description = '\n 在顶部栏显示吸附选项',
        default = True)

    destructive_menu: BoolProperty(
        name = names['destructive_menu'],
        description = '\n 在顶部栏显示破坏性行为的菜单',
        default = True)

    mode_label: BoolProperty(
        name = names['mode_label'],
        description = '\n 在顶部栏显示模式标签',
        default = True)

    shape_label: BoolProperty(
        name = names['shape_label'],
        description = '\n 在顶部栏显示形状标签',
        default = True)

    operation_label: BoolProperty(
        name = names['operation_label'],
        description = '\n 在顶部栏显示操作标签',
        default = True)

    surface_label: BoolProperty(
        name = names['surface_label'],
        description = '\n 在顶部栏显示表面标签',
        default = True)

    snap_label: BoolProperty(
        name = names['snap_label'],
        description = '\n 在顶部栏显示吸附标签',
        default = True)

    wire_only: BoolProperty(
        name = names['wire_only'],
        description = '\n 仅显示形状的线框',
        update = update_shader,
        default = False)

    wire_width: IntProperty(
        name = names['wire_width'],
        description = '\n 绘制线宽（以像素为单位，按 DPI 计算）',
        subtype = 'PIXEL',
        default = 1)

    stipple_width: IntProperty(
        name = names['stipple_width'],
        description = '\n 绘制点线宽（以像素为单位，按 DPI 计算）',
        subtype = 'PIXEL',
        default = 2)

    thick_wire: BoolProperty(
        name = names['thick_wire'],
        description = '\n 在仅显示线框时增加线框厚度',
        default = False)

    wire_size_factor: IntProperty(
        name = '大小倍增器',
        description = '\n 厚线设置倍增器',
        min = 2,
        soft_max = 5,
        default = 2)

    snap_dot_size: IntProperty(
        name = '吸附点大小',
        description = '\n 吸附点的大小',
        subtype = 'PIXEL',
        soft_min = 5,
        soft_max = 50,
        default = 12)

    dots: BoolProperty(
        name = names['dots'],
        description = '\n 在锁定状态下显示点操作员',
        default = True)

    dot_size: IntProperty(
        name = '点大小',
        description = '\n 操作点大小',
        subtype = 'PIXEL',
        soft_min = 5,
        soft_max = 50,
        default = 10)

    snap_dot_factor: IntProperty(
        name = '检测大小因子',
        description = '\n 检测大小因子',
        soft_min = 1,
        soft_max = 20,
        default = 2)

    dot_factor: IntProperty(
        name = '检测大小因子',
        description = '\n 检测大小因子',
        soft_min = 1,
        soft_max = 20,
        default = 2)

    dot_size_ngon: IntProperty(
        name = '点大小 Ngon',
        description = '\n Ngon 点大小',
        subtype = 'PIXEL',
        soft_min = 5,
        soft_max = 50,
        default = 6)

    bounds: BoolProperty(
        name = names['bounds'],
        description = '\n 在模态期间绘制边界框',
        default = True)

    topbar_pad: BoolProperty(
        name = '顶部栏填充',
        description = '\n 在顶部栏中元素之间添加空间',
        default = True)

    pad_menus: BoolProperty(
        name = '菜单填充',
        description = '\n 在顶部栏中填充最右侧菜单元素',
        default = True)

    padding: IntProperty(
        name = '填充',
        description = '\n 顶部栏间距。间距过大会挤占其他工具的空间。',
        # min = 1,
        min = 0,
        soft_max = 3,
        default = 0)

    middle_pad: IntProperty(
        name = '中间',
        description = '\n 顶部栏中央的额外间距。间距过大会挤占其他工具的空间。',
        min = 0,
        soft_max = 24,
        default = 0)

    update_fps: IntProperty(
        name = '着色器更新 FPS',
        description = '\n 以此帧速率更新着色器',
        min = 1,
        soft_min = 30,
        soft_max = 120,
        default = 60)

    shape_fade_time_in: IntProperty(
        name = '形状',
        description = '\n 形状渐隐所需的时间（毫秒）',
        min = 0,
        soft_max = 200,
        default = 0)

    shape_fade_time_out: IntProperty(
        name = '形状退出',
        description = '\n 形状渐隐所需的时间（毫秒）',
        min = 0,
        soft_max = 200,
        default = 60)

    shape_fade_time_out_extract: IntProperty(
        name = '形状退出',
        description = '\n 提取的形状渐隐所需的时间（毫秒）',
        min = 0,
        soft_max = 2400,
        default = 700)

    dot_fade_time_in: IntProperty(
        name = '点',
        description = '\n 点小部件渐隐所需的时间（毫秒）',
        min = 0,
        soft_max = 200,
        default = 100)

    dot_fade_time_out: IntProperty(
        name = '点退出',
        description = '\n 点小部件逐渐消失所需的时间（毫秒）',
        min = 0,
        soft_max = 200,
        default = 100)

    grid_fade_time_in: IntProperty(
        name = '网格',
        description = '\n 网格渐隐所需的时间（毫秒）',
        min = 1,
        soft_max = 200,
        default = 0)

    grid_fade_time_out: IntProperty(
        name = '网格退出',
        description = '\n 网格渐隐所需的时间（毫秒）',
        min = 0,
        soft_max = 200,
        default = 100)

    grid_mode: BoolProperty(
        name = names['grid_mode'],
        description = '\n 将网格更改为与形状模式匹配',
        default = False)

    sound_volume: IntProperty(
        name = '声音音量',
        description = '\n 切割的声音音量',
        subtype = 'PERCENTAGE',
        min = 0,
        max = 100,
        default = 10)

    show_shape_wire: BoolProperty(
        name = names['show_shape_wire'],
        description = '\n 加载形状将显示线框颜色变化',
        default = False)

    statusbar_display: EnumProperty(
        name = '状态栏显示',
        description = '允许选择状态栏错误消息位置',
        items = [
            ('DEFAULT', '默认', '', '', 1),
            ('LEFT', '左', '', '', 2),
            ('CENTER', '中心', '', '', 3),
            ('RIGHT', '右', '', '', 4),
            ('REMOVE', '移除', '', '', 5)],
        default = 'DEFAULT')

    simple_pie: BoolProperty(
        name = '简单派菜单',
        description = '\n 使用简单派菜单（D-键）',
        default = False)

    mirror_gizmo_loc: EnumProperty(
        name = '镜像 控件 位置',
        description = '绘制镜像 控件 的位置',
        items = [
            ('CENTER', '中心', '形状中心'),
            ('MIRROR_POINT', '镜像点', '镜像所用的基准点。')],
        default = 'MIRROR_POINT')

def draw(preference, context, layout):
    column = layout.column(align=True)

    # shape
    header(preference, column.box(), 'display_shape')

    if preference.expand.display_shape:
        box_split = column.box().split(align=True, factor=0.5)

        left = box_split.column(align=True)
        label_split(left, 'WireFrame:')

        label_row(preference.display, 'wire_width', left.row(align=True), '宽度')
        label_row(preference.display, 'wire_size_factor', left.row(align=True), '大小倍增器')

        left.separator()
        label_row(preference.display, 'wire_only', left.row(), toggle=True)
        label_row(preference.display, 'thick_wire', left.row(), '粗线条', toggle=True)

        right = box_split.column(align=True)
        label_split(right, 'Fade Time (ms):')
        label_row(preference.display, 'shape_fade_time_in', right.row(align=True), label='In')
        label_row(preference.display, 'shape_fade_time_out', right.row(align=True), label='Out')

        if preference.display.shape_fade_time_out in time_code.keys():
            right.separator()
            label_split(right, 'SFX ENABLED!')
            label_row(preference.display, 'sound_volume', right.row(align=True), label='Volume')

            right.separator()

        else:
            right.label(text='')
            right.label(text='')
            right.separator()
            right.separator()

        label_row(preference.display, 'update_fps', right.row(align=True), '更新 FPS')

    # widget
    column.separator()
    header(preference, column.box(), 'display_widget')

    if preference.expand.display_widget:
        box_split = column.box().split(align=True, factor=0.5)

        left = box_split.column(align=True)
        label_split(left, 'Dots:')
        label_row(preference.display, 'dot_size', left.row(align=True), '大小')
        label_row(preference.display, 'dot_factor', left.row(align=True), '悬停因子')

        left.separator()
        label_split(left, 'Fade Time (ms):')
        label_row(preference.display, 'dot_fade_time_in', left.row(align=True), label='In')
        label_row(preference.display, 'dot_fade_time_out', left.row(align=True), label='Out')

        left.separator()
        label_row(preference.display, 'dots', left.row(align=False), '使用点', toggle=True)

        right = box_split.column(align=True)
        label_split(right, 'Snap Dots:')
        label_row(preference.display, 'snap_dot_size', right.row(align=True), '大小')
        label_row(preference.display, 'snap_dot_factor', right.row(align=True), '悬停因子')

        right.separator()
        label_split(right, 'Grid Fade (ms):')
        label_row(preference.display, 'grid_fade_time_in', right.row(align=True), label='In')
        label_row(preference.display, 'grid_fade_time_out', right.row(align=True), label='Out')
        right.separator()

        label_row(preference.display, 'mirror_gizmo_loc', right.row(align=True), label='Mirror Gizmo')

    # tool interface
    column.separator()
    header(preference, column.box(), 'display_tool_interface')

    if preference.expand.display_tool_interface:
        box_split = column.box().split(align=True, factor=0.5)

        left = box_split.column(align=True)
        # left.separator()

        row = left.row()
        row.alignment = 'CENTER'
        row.label(text='工具栏')

        label_row(preference.display, 'simple_topbar', left.row(), '精简', toggle=True)

        left.separator()
        header(preference, left.box(), 'display_tool_interface_decorations')

        if preference.expand.display_tool_interface_decorations:
            box = left.box()
            label_row(preference.display, 'snap', box.row(), '吸附选项', toggle=True)
            box.separator()
            label_row(preference.display, 'mode_label', box.row(), toggle=True)
            label_row(preference.display, 'shape_label', box.row(), toggle=True)
            label_row(preference.display, 'operation_label', box.row(), toggle=True)
            label_row(preference.display, 'surface_label', box.row(), toggle=True)
            label_row(preference.display, 'snap_label', box.row(), toggle=True)
            box.separator()
            label_row(preference.display, 'destructive_menu', box.row(), toggle=True)

        left.separator()
        label_split(left, 'Padding:')
        if preference.display.topbar_pad:
            label_row(preference.display, 'padding', left.row(align=True), label='Amount')
            label_row(preference.display, 'middle_pad', left.row(align=True), label='Middle')
            left.separator()
            label_row(preference.display, 'pad_menus', left.row(), label='Pad Menus', toggle=True)

        else:
            label_row(preference.display, 'middle_pad', left.row(align=True), label='Middle')
            left.separator()

        label_row(preference.display, 'topbar_pad', left.row(), label='Enabled', toggle=True)

        right = box_split.column(align=True)

        label_row(preference.display, 'override_headers', right.row(), toggle=True)
        right.separator()

        label_row(preference.display, 'simple_pie', right.row(), '简单派菜单', toggle=True)
        label_row(preference.display, 'simple_helper', right.row(), toggle=True)
        right.separator()

        right.separator()
        label_row(preference.display, 'statusbar_display', right.row(), '错误位置')
        label_row(preference.keymap, 'enable_toolsettings', right.row(), '显示顶部菜单', toggle=True)
        right.separator()

    column.separator()

    split = column.split(align=True, factor=0.5)

    left = split.column(align=True)
    label_row(preference.display, 'tab', left.row(), '标签（N面板）')

    right = split.column(align=True)
    label_row(preference.behavior, 'use_dpi_factor', right.row(), label='Use DPI Factoring', toggle=True)
