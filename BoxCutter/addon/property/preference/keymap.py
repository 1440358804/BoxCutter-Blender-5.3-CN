import bpy

from bpy.types import PropertyGroup
from bpy.props import *

from . utility import update, header, label_split, label_row
from ... panel.utility import preset
from ... operator.shape.utility import change
from ... property.utility import names


def pie_hotkey(keymap, context):
    wm = context.window_manager
    active_keyconfig = wm.keyconfigs.active
    addon_keyconfig = wm.keyconfigs.addon

    # for kc in (active_keyconfig, addon_keyconfig):
    for kc in (addon_keyconfig, ):
        for mode in ('Object', 'Edit Mesh'):
            km = kc.keymaps.get(F'3D View Tool: {mode}, BoxCutter') if kc else None
            if km is None:
                continue
            for kmi in km.keymap_items:
                if kmi.idname == 'wm.call_menu_pie' and kmi.properties.name == 'BC_MT_pie':
                    kmi.ctrl = keymap.d_helper
                if kmi.idname == 'bc.helper':
                    kmi.ctrl = not keymap.d_helper


class shift_operations(PropertyGroup):
    name: StringProperty(update=update.shift_operation_preset)
    operation: StringProperty(default='TAPER')

    draw: BoolProperty(
        name = '绘制',
        description = '\n 在绘制操作期间允许 Shift 操作',
        update = update.shift_in_operation,
        default = False)

    extrude: BoolProperty(
        name = '挤出',
        description = '\n 在挤出操作期间允许 Shift 操作',
        update = update.shift_in_operation,
        default = True)

    offset: BoolProperty(
        name = '偏移',
        description = '\n 在偏移操作期间允许 Shift 操作',
        update = update.shift_in_operation,
        default = True)

    move: BoolProperty(
        name = '移动',
        description = '\n 在移动操作期间允许 Shift 操作',
        update = update.shift_in_operation,
        default = False)

    rotate: BoolProperty(
        name = '旋转',
        description = '\n 在旋转操作期间允许 Shift 操作',
        update = update.shift_in_operation,
        default = False)

    scale: BoolProperty(
        name = '缩放',
        description = '\n 在缩放操作期间允许 Shift 操作',
        update = update.shift_in_operation,
        default = False)

    array: BoolProperty(
        name = '阵列',
        description = '\n 在阵列操作期间允许 Shift 操作',
        update = update.shift_in_operation,
        default = False)

    solidify: BoolProperty(
        name = '实体化',
        description = '\n 在实体化操作期间允许 Shift 操作',
        update = update.shift_in_operation,
        default = False)

    bevel: BoolProperty(
        name = '倒角',
        description = '\n 在倒角操作期间允许 Shift 操作',
        update = update.shift_in_operation,
        default = False)

    displace: BoolProperty(
        name = '置换',
        description = '\n 在位移操作期间允许 Shift 操作',
        update = update.shift_in_operation,
        default = False)

    taper: BoolProperty(
        name = '锥化',
        description = '\n 在锐化操作期间允许 Shift 操作',
        update = update.shift_in_operation,
        default = False)


class bc(PropertyGroup):
    allow_selection: BoolProperty(
        name = names['allow_selection'],
        description = '\n 保持鼠标点击以便选择视口',
        update = change.allow_selection,
        default = True)

    edit_disable_modifiers: BoolProperty(
        name = names['edit_disable_modifiers'],
        description = ('\n 在编辑模式下禁用 Ctrl 和 Shift 配合鼠标左键绘制形状。'),
        default = True)

    d_helper: BoolProperty(
        name = names['d_helper'],
        description = '\n 使用 D 辅助工具而不是默认派菜单',
        update = pie_hotkey,
        default = True)

    enable_surface_toggle: BoolProperty(
        name = names['enable_surface_toggle'],
        description = '\n 使用 Alt-W 将表面绘制方法从对象切换到光标',
        default = False)

    alt_preserve: BoolProperty(
        name = '保持 Alt',
        description = '\n 在切割过程中保持 Alt 以用于其他导航控制',
        default = False)

    rmb_preserve: BoolProperty(
        name = '保持 RMB',
        description = '\n 在切割过程中保持 RMB 以用于其他导航控制',
        default = False)

    release_lock: BoolProperty(
        name = '松开锁定',
        description = '\n 在第一次鼠标释放后锁定形状（Tab）\n\n SHIFT 或 CTRL - 额外锁定选项',
        update = update.release_lock,
        default = False)

    release_lock_lazorcut: BoolProperty(
        name = '释放锁定贯穿切割',
        description = '\n 执行贯穿切割后锁定形状',
        default = False)

    release_lock_repeat: BoolProperty(
        name = names['release_lock_repeat'],
        description = '\n 执行重复后锁定形状',
        default = False)

    quick_execute: BoolProperty(
        name = names['quick_execute'],
        description = '\n 快速执行释放时的切割',
        default = False)

    make_active: BoolProperty(
        name = names['make_active'],
        description = '\n 按住 Shift 时激活形状以保持其存在',
        default = True)

    rmb_cancel_ngon: BoolProperty(
        name = '右键取消 Ngon',
        description = '\n 在右键单击时取消 Ngon，而不是删除点',
        default = False)

    ctrl_multiplier: FloatProperty(
        name = 'Ctrl 因子',
        description = '\n 按住 Ctrl 时调整鼠标移动对操作的影响。\n',
        min = 0,
        soft_max = 10,
        default = 5)

    alt_draw: BoolProperty(
        name = 'Alt 中心',
        description = '\n 按住 Alt 绘制时将切割体居中',
        default = True)

    alt_double_extrude: BoolProperty(
        name = 'Alt 双重挤出',
        description = '\n Alt 挤出/偏移切割体双向',
        default = True)

    shift_draw: BoolProperty(
        name = 'Shift 均匀',
        description = '\n 按住 Shift 均匀扩展切割体',
        default = True)

    scroll_adjust_circle: BoolProperty(
        name = names['scroll_adjust_circle'],
        description = '\n Shift + 滚轮调整使用圆形时的顶点计数',
        default = True)

    alt_scroll_shape_type: BoolProperty(
        name = names['alt_scroll_shape_type'],
        description = '\n Alt + 滚轮动态更改形状',
        update = change.alt_scroll_shape_type,
        default = True)

    enable_toolsettings: BoolProperty(
        name = '启用工具设置',
        description = '\n 启用工具设置区域，当通过快捷键激活 BoxCutter',
        default = True)

    view_pie: BoolProperty(
        name = '视图饼图',
        description = '\n 允许使用重音符/波浪键使用视图饼图',
        default = True)

    shift_operation_enable: BoolProperty(
        name = names['shift_operation_enable'],
        description = '\n 启用 Shift 操作行为',
        update = update.shift_operation,
        default = False)

    shift_operation: EnumProperty(
        name = names['shift_operation'],
        description = '\n 在其他操作期间按住 Shift 时分配跳转到某个操作',
        items = [
            # ('DRAW', 'Draw', '', 'GREASEPENCIL', 0),
            # ('EXTRUDE', 'Extrude', '', 'ORIENTATION_NORMAL', 1),
            # ('OFFSET', 'Offset', '', 'MOD_OFFSET', 2),
            ('MOVE', '移动', '', 'RESTRICT_SELECT_ON', 3),
            ('ROTATE', '旋转', '', 'DRIVER_ROTATIONAL_DIFFERENCE', 4),
            ('SCALE', '缩放', '', 'FULLSCREEN_EXIT', 5),
            ('ARRAY', '阵列', '', 'MOD_ARRAY', 6),
            ('SOLIDIFY', '实体化', '', 'MOD_SOLIDIFY', 7),
            ('BEVEL', '倒角', '', 'MOD_BEVEL', 8),
            # ('DISPLACE', 'Displace', '', 'MOD_DISPLACE', 9),
            ('TAPER', '锥化', '', 'FULLSCREEN_ENTER', 10)],
        update = update.shift_operation_presets,
        default = 'TAPER')

    shift_operation_preset: StringProperty(
        name = names['shift_operation_preset'],
        description = '当前活动的 Shift 操作预设',
        update = update.shift_operation,
        default = '')

    ngon_last_line_threshold: IntProperty(
        name = names['ngon_last_line_threshold'],
        description = '\n 鼠标与切割起点的距离阈值，用于判断是否重复上一次切割。',
        subtype = 'PIXEL',
        min = 0,
        default = 5)

    repeat_threshold: IntProperty(
        name = names['repeat_threshold'],
        description = '\n 鼠标与切割起点的距离阈值，用于判断是否重复上一次切割。',
        subtype = 'PIXEL',
        min = 0,
        default = 5)

    repeat_single_click: BoolProperty(
        name = names['repeat_single_click'],
        description = '\n 按住 CTRL 时仅需单击',
        default = False)

    alternate_extrude: BoolProperty(
        name = '备用挤出',
        description = '\n 在形状被锁定或视图改变之前执行备用挤出调整',
        default = False)

    shift_operation_presets: CollectionProperty(type=shift_operations)
    shift_in_operations: PointerProperty(type=shift_operations)


def draw(preference, context, layout):
    keymap = context.window_manager.keyconfigs.user.keymaps['3D View']
    keymap_items = keymap.keymap_items

    column = layout.column(align=True)

    # bindings

    # behavior
    # column.separator()
    header(preference, column.box(), 'input_behavior')

    if preference.expand.input_behavior:
        box_split = column.box().split(factor=0.5)

        left = box_split.column(align=True)

        #  mouse
        header(preference, left.box(), 'input_behavior_mouse')

        if preference.expand.input_behavior_mouse:
            box = left.box()
            label_row(preference.keymap, 'allow_selection', box.row(), '编辑模式点击', toggle=True)
            label_row(preference.keymap, 'release_lock', box.row(), '松开锁定', toggle=True)
            label_row(preference.keymap, 'release_lock_lazorcut', box.row(), '贯穿切割锁定', toggle=True)

            box.separator()
            label_row(preference.keymap, 'rmb_cancel_ngon', box.row(), label='RMB Cancel Ngon', toggle=True)
            label_row(preference.keymap, 'rmb_preserve', box.row(), label='RMB Preserve')

            box.separator()
            label_row(preference.keymap, 'scroll_adjust_circle', box.row())

        left.separator()
        label_row(preference.keymap, 'quick_execute', left.row(), toggle=True)

        right = box_split.column(align=True)

        #  keyboard
        header(preference, right.box(), 'input_behavior_keyboard')

        if preference.expand.input_behavior_keyboard:
            box = right.box()

            box.separator()
            label_row(preference.keymap, 'd_helper', box.row(), '助手或饼菜单（D）', toggle=True)
            label_row(preference.keymap, 'view_pie', box.row(), '查看饼状菜单（~键）', toggle=True)

            box.separator()
            label_row(preference.keymap, 'edit_disable_modifiers', box.row(), '编辑模式修改器', toggle=True)

            box.separator()
            label_row(preference.keymap, 'alt_preserve', box.row(), 'Alt 保持', toggle=True)
            label_row(preference.keymap, 'alt_scroll_shape_type', box.row(), 'Alt 滚动形状', toggle=True)
            label_row(preference.keymap, 'alt_draw', box.row(), 'Alt 中心', toggle=True)
            label_row(preference.keymap, 'alt_double_extrude', box.row(), 'Alt 双重挤出', toggle=True)

            box.separator()
            label_row(preference.keymap, 'shift_draw', box.row(), label='Shift Uniform', toggle=True)

            row = box.row(align=True)
            row.separator()
            row.separator()
            row.separator()
            preset.shift_operation_draw(row, context)

            box.separator()
            label_row(preference.keymap, 'ctrl_multiplier', box.row(), 'Ctrl 因子')
            label_row(preference.keymap, 'enable_surface_toggle', box.row(), '交换表面', toggle=True)

        right.separator()

        label_row(keymap_items['bc.tool_activate'].properties, 'swap_tools', right.row(), label='Swap Active Tools', toggle=True)

    column.separator()

    split = column.split(align=True, factor=0.5)

    left = split.column()
    row = left.row()
    row.separator()
    row.label(text='活动工具')
    row.prop(keymap_items['bc.tool_activate'], 'type', text='', full_event=True)

    right = split.column()
    label_row(preference.keymap, 'alternate_extrude', right.row(), '备用挤出', toggle=True)

