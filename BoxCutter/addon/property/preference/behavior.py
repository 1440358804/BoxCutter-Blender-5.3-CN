import bpy

from bpy.types import PropertyGroup
from bpy.props import BoolProperty, IntProperty, EnumProperty, PointerProperty, CollectionProperty, StringProperty

from . utility import update, label_row, header
from .... utility import addon, modifier
from ... import toolbar
from ... property.utility import names

from ... operator.shape.utility import tracked_states


def shape_type(self, context):
    if toolbar.option().shape_type != self.shape_type:
        if self.shape_type == 'CUSTOM':
            if context.active_object and context.mode == 'OBJECT': # custom poll
                return bpy.ops.bc.custom()

            op = toolbar.option()
            op.shape_type = 'CUSTOM'
            context.workspace.tools.update()

            return

        getattr(bpy.ops.bc, self.shape_type.lower())()

def update_shader(self, context):
    tracked_states.shader_batch = True


class helper_expand(PropertyGroup):
    value: BoolProperty(default=False)


class bc_helper(PropertyGroup):
    expand: CollectionProperty(type=helper_expand)

    shape_type: EnumProperty(
        name = '形状类型',
        # description = 'Shape',
        update = shape_type,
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



class bc(PropertyGroup):

    # quick_execute: BoolProperty(
    #     name = names['quick_execute'],
    #     description = '\n Quickly execute cuts on release',
    #     default = False)

    auto_ortho: BoolProperty(
        name = names['auto_ortho'],
        description = '\n 自动进入正交视图进行作业切割',
        default = False)

    ortho_view_align: BoolProperty(
        name = names['ortho_view_align'],
        description = '\n 自动在视口为正交时进入视图投影',
        default = False)

    boolean_solver: EnumProperty(
        name=names['boolean_solver'],
        description='',
        items=[('FLOAT', '快速（浮点）', '使用浮点求解器，速度较快'),
               ('EXACT', '精确', '使用精确求解器，适合重叠或共面的几何体')],
        update=update.boolean_solver,
        default='FLOAT')

    parent_shape: BoolProperty(
        name = names['parent_shape'],
        description = '\n 将切割体设为目标物体的子级',
        default = True)

    autohide_shapes: BoolProperty(
        name = '自动隐藏形状',
        description = '\n 在切割时隐藏之前制作的未选择切割体',
        default = True)

    hide_make_shapes: BoolProperty(
        name = names['hide_make_shapes'],
        description = '\n 在形状创建期间隐藏灰色（制作）形状',
        update = update.hide_make_shapes,
        default = False)

    apply_slices: BoolProperty(
        name = names['apply_slices'],
        description = '\n 在切割对象上应用切割',
        default = False)

    inset_bevel: BoolProperty(
        name = names['inset_bevel'],
        description = '\n 尝试仅在插入区域内倒角边缘（实验性）',
        update = update.inset_bevel,
        default = False)

    recut: BoolProperty(
        name = names['recut'],
        description = '\n 移除切片上原有的布尔修改器',
        update = update.rebool,
        default = False)

    inset_slice: BoolProperty(
        name = names['inset_slice'],
        description = '\n 从插入区域创建切割',
        update = update.rebool,
        default = False)

    show_wire: BoolProperty(
        name = names['show_wire'],
        description = '\n 在目标上显示线框',
        default = False)

    apply_scale: BoolProperty(
        name = names['apply_scale'],
        description = '\n 如果目标被缩放则应用缩放',
        default = True)

    auto_smooth: BoolProperty(
        name = names['auto_smooth'],
        description = '\n 在切割时自动平滑几何体',
        default = True)

    join_flip_z: BoolProperty(
        name = names['join_flip_z'],
        description = '\n 在联接操作期间，沿 Z 轴翻转形状以适应自定义形状',
        default = True)

    join_exact: BoolProperty(
        name = names['join_exact'],
        description = '\n 并集使用精确布尔求解器，不额外偏移切割体',
        default = False)

    # make_active: BoolProperty(
    #     name = names['make_active'],
    #     description = '\n Make the shape active when holding shift to keep it',
    #     default = True)

    draw_line: BoolProperty(
        name = names['draw_line'],
        description = '\n 首先绘制方向线',
        update = update.shape_type,
        default = False)

    hops_mark: BoolProperty(
        name = names['hops_mark'],
        description = '\n 按 Hard Ops 助手的设置标记边界 ',
        default = False)

    cut_through: BoolProperty(
        name = names['cut_through'],
        description = '\n 对齐视图时，使用贯穿切割沿投影方向切穿网格。 ',
        default = True)

    set_origin: EnumProperty(
        name = names['set_origin'],
        description = '原点',
        items = [
            ('MOUSE', '鼠标位置', '\n 鼠标位置', 'RESTRICT_SELECT_OFF', 1),
            ('CENTER', '中心', '\n 初始居中', 'SNAP_FACE_CENTER', 2),
            ('BBOX', '边界框中心', '\n 边界框中心', 'PIVOT_BOUNDBOX', 3),
            ('ACTIVE', '活动元素', '\n 活动元素', 'PIVOT_ACTIVE', 4)],
        default = 'BBOX')

    show_shape: BoolProperty(
        name = names['show_shape'],
        description = '\n 完成后显示形状对象',
        update = update_shader,
        default = False)

    accucut: BoolProperty(
        name = names['accucut'],
        description = '对齐和贯穿切割中更好的准确定位',
        default = True)

    simple_trace: BoolProperty(
        name = names['simple_trace'],
        description = '\n 使用简单的边界立方体进行光线追踪（更快）',
        default = False)

    orient_method: EnumProperty(
        name = names['orient_method'],
        description = '使用指定方法对齐绘图',
        items = [
            ('LOCAL', '局部', '\n 局部'),
            ('NEAREST', '最近的边', '\n 最近的边'),
            ('TANGENT', '最长边', '\n 最长边'),
            ('FACE_FIT', '面适应', '\n 面适应'),
            # ('TANGENTDIAGONAL', 'Farthest Edge', '\n Edge farthest from any vertex'),
            # ('TANGENTEDGEPAIR', 'Longest Disconnected Edges', '\n Longest Disconnected Edges'),
            # ('TANGENTVERTDIAGONAL', 'Most Distant Vertices', '\n Most Distant Vertices'),
            ],
        default = 'LOCAL')

    orient_active_edge: BoolProperty(
        name = '使用活动边缘进行对齐',
        description = '\n 如果可用，活动边缘将用作对齐',
        default = True)

    cutter_uv: BoolProperty(
        name = '切割体 UV',
        description = '\n 为切割体添加 UV',
        default = False)

    use_dpi_factor: BoolProperty(
        name = '根据显示器的 DPI 调整绘制尺寸。',
        description = ('\n 根据显示器的 DPI 调整绘制尺寸。'),
        default = True)

    surface_extract: BoolProperty(
        name = '表面提取',
        description = ('\n 使用表面提取算法生成自定义切割体。\n'),
        default = True)

    persistent_taper: BoolProperty(
        name = names['persistent_taper'],
        description = '\n 保持锥度量持久',
        default = False)

    clamp_inset: BoolProperty(
        name = names['clamp_inset'],
        description = '\n 自动限制插入',
        default = False)

    helper: PointerProperty(type=bc_helper)

    sort_modifiers: BoolProperty(
        name = names['sort_modifiers'],
        description = '\n 排序修改器顺序',
        update = update.sync_sort,
        default = True)

    sort_nodes: BoolProperty(
        name = '几何节点排序',
        description = '\n 确保几何节点修改器放在任何已创建的布尔修改器之后',
        update = update.sync_sort,
        default = False)

    sort_bevel: BoolProperty(
        name = '倒角排序',
        description = '\n 确保倒角修改器放在任何已创建的布尔修改器之后',
        update = update.sync_sort,
        default = True)

    sort_weighted_normal: BoolProperty(
        name = '加权法线排序',
        description = '\n 确保加权法线修改器放在任何已创建的布尔修改器之后',
        update = update.sync_sort,
        default = True)

    sort_array: BoolProperty(
        name = '阵列排序',
        description = '\n 确保阵列修改器放在任何已创建的布尔修改器之后',
        update = update.sync_sort,
        default = True)

    sort_mirror: BoolProperty(
        name = '镜像排序',
        description = '\n 确保镜像修改器放在任何已创建的布尔修改器之后',
        update = update.sync_sort,
        default = True)

    sort_solidify: BoolProperty(
        name = '实体化排序',
        description = '\n 确保实体化修改器放在任何已创建的布尔修改器之后',
        update = update.sync_sort,
        default = False)

    sort_triangulate: BoolProperty(
        name = '三角化排序',
        description = '\n 确保三角化修改器放在任何已创建的布尔修改器之后',
        update = update.sync_sort,
        default = True)

    sort_simple_deform: BoolProperty(
        name = '简易形变排序',
        description = '\n 确保简单变形修改器放在任何已创建的布尔修改器之后',
        update = update.sync_sort,
        default = True)

    sort_decimate: BoolProperty(
        name = '精简排序',
        description = '\n 确保简化修改器放在任何已创建的布尔修改器之后',
        update = update.sync_sort,
        default = False)

    sort_remesh: BoolProperty(
        name = '重构网格排序',
        description = '\n 确保重建网格修改器放在任何已创建的布尔修改器之后',
        update = update.sync_sort,
        default = True)

    sort_subsurf: BoolProperty(
        name = '表面细分排序',
        description = '\n 确保细分修改器放在任何已创建的布尔修改器之后',
        update = update.sync_sort,
        default = False)

    sort_weld: BoolProperty(
        name = '焊接排序',
        description = '\n 确保焊接修改器放在任何已创建的布尔修改器之后',
        update = update.sync_sort,
        default = False)

    sort_uv_project: BoolProperty(
        name = 'UV 投射排序',
        description = '\n 确保 UV 投影修改器放在任何已创建的布尔修改器之后',
        update = update.sync_sort,
        default = True)

    sort_bevel_last: BoolProperty(
        name = '倒角排序',
        description = '\n 仅在排序时影响最近的倒角修改器',
        update = update.sync_sort,
        default = True)

    sort_weighted_normal_last: BoolProperty(
        name = '加权法线排至末尾',
        description = '\n 仅在排序时影响最近的加权法线修改器',
        update = update.sync_sort,
        default = True)

    sort_array_last: BoolProperty(
        name = '阵列排至末尾',
        description = '\n 仅在排序时影响最近的阵列修改器',
        update = update.sync_sort,
        default = True)

    sort_nodes_last: BoolProperty(
        name = '几何节点排至末尾',
        description = '\n 仅在排序时影响最近的节点修改器',
        update = update.sync_sort,
        default = True)

    sort_mirror_last: BoolProperty(
        name = '镜像排至末尾',
        description = '\n 仅在排序时影响最近的镜像修改器',
        update = update.sync_sort,
        default = True)

    sort_solidify_last: BoolProperty(
        name = '实体化排至末尾',
        description = '\n 仅在排序时影响最近的实体化修改器',
        update = update.sync_sort,
        default = False)

    sort_triangulate_last: BoolProperty(
        name = '三角化排至末尾',
        description = '\n 仅在排序时影响最近的三角化修改器',
        update = update.sync_sort,
        default = True)

    sort_simple_deform_last: BoolProperty(
        name = '简易形变排至末尾',
        description = '\n 仅在排序时影响最近的简单变形修改器',
        update = update.sync_sort,
        default = True)

    sort_decimate_last: BoolProperty(
        name = '精简排至末尾',
        description = '\n 仅在排序时影响最近的简化修改器',
        update = update.sync_sort,
        default = False)

    sort_remesh_last: BoolProperty(
        name = '重构网格排至末尾',
        description = '\n 仅在排序时影响最近的重建网格修改器',
        update = update.sync_sort,
        default = True)

    sort_subsurf_last: BoolProperty(
        name = '表面细分排至末尾',
        description = '\n 仅在排序时影响最近的细分修改器',
        update = update.sync_sort,
        default = False)

    sort_weld_last: BoolProperty(
        name = '焊接排至末尾',
        description = '\n 仅在排序时影响最近的焊接修改器',
        update = update.sync_sort,
        default = True)

    sort_uv_project_last: BoolProperty(
        name = 'UV 投射排至末尾',
        description = '\n 仅在排序时影响最近的 UV 投影修改器',
        update = update.sync_sort,
        default = True)

    sort_bevel_ignore_weight: BoolProperty(
        name = '忽略权重倒角',
        description = '\n 在排序时忽略使用权重限制方法的倒角修改器',
        update = update.sync_sort,
        default = True)

    sort_bevel_ignore_vgroup: BoolProperty(
        name = '忽略 V组倒角',
        description = '\n 在排序时忽略使用顶点组限制方法的倒角修改器',
        update = update.sync_sort,
        default = True)

    sort_bevel_ignore_only_verts: BoolProperty(
        name = '仅顶点倒角',
        description = '\n 在排序时忽略只使用顶点选项的倒角修改器',
        update = update.sync_sort,
        default = True)

    sort_depth: IntProperty(
        name = '排序深度',
        description = '\n 从栈底进行排序的修改器数量。 0 排序整个栈',
        update = update.sort_depth,
        min = 0,
        default = 6)

    sort_char: StringProperty(
        name = '排序标志',
        description = '\n 以此文本字符前缀修改器名称，该修改器将被排序。 \n 注意：在使用这些标志之前检查上述选项。 \n 许多行为适用于常见的修改器',
        update = update.sort_char,
        maxlen = 1,
        default = '*')

    sort_ignore_char: StringProperty(
        name = '忽略标志',
        description = '\n 以此文本字符前缀修改器名称，该修改器将被忽略。 \n 默认： 空格',
        update = update.sort_ignore_char,
        maxlen = 1,
        default = ' ')

    sort_last_char: StringProperty(
        name = '排序最后标志',
        description = '\n 以此文本字符前缀修改器名称，当排序时将其视为该类型的最近修改器。 \n 注意：栈中最低修改器将优先考虑具有此标志的修改器\n\n 前缀双倍以强制',
        update = update.sort_last_char,
        maxlen = 1,
        default = '!')

    sort_lock_above_char: StringProperty(
        name = '锁定上方标志',
        description = '\n 以此文本字符前缀修改器名称，将使其在上方修改器下方',
        update = update.sort_lock_above_char,
        maxlen = 1,
        default = '^')

    sort_lock_below_char: StringProperty(
        name = '锁定下方标志',
        description = '\n 以此文本字符前缀修改器名称，将使其在下方修改器上方',
        update = update.sort_lock_below_char,
        maxlen = 1,
        default = '.')

    sort_stop_char: StringProperty(
        name = '停止标志',
        description = '\n 以此文本字符前缀修改器名称，将不对其或栈中上方的任何修改器进行排序。 \n 注意：包括那些带有前缀的修改器',
        update = update.sort_stop_char,
        maxlen = 1,
        default = '_')

    keep_modifiers: BoolProperty(
        name = names['keep_modifiers'],
        description = '\n 选择将在形状上应用的修改器',
        default = True)

    keep_array: BoolProperty(
        name = '保留阵列',
        description = '\n 保留切割体的阵列修改器',
        default = True)

    keep_bevel: BoolProperty(
        name = '保留倒角',
        description = '\n 保留形状倒角修改器',
        default = True)

    keep_solidify: BoolProperty(
        name = '保留实体化',
        description = '\n 保留形状实体化修改器',
        default = True)

    keep_weld: BoolProperty(
        name = '保留焊接',
        description = '\n 保留形状焊接修改器',
        default = True)

    keep_mirror: BoolProperty(
        name = '保留镜像',
        description = '\n 保留形状镜像修改器',
        default = True)

    keep_screw: BoolProperty(
        name = '保留螺旋',
        description = '\n 保留形状旋转修改器 \n *需要 Modifier Circle',
        default = False)

    keep_lattice: BoolProperty(
        name = '保留格子',
        description = '\n 保留形状网格修改器',
        default = False)

    keep_lattice_taper: BoolProperty(
        name = '保留锥形网格',
        description = '\n 保留形状网格修改器（如已锥形）',
        default = False)


def draw(preference, context, layout):
    column = layout.column(align=True)

    box = column.box()
    header(preference, box, 'behavior_modifier')

    if preference.expand.behavior_modifier:
        box = column.box()
        box_split = box.split(align=True, factor=0.65)

        left = box_split.column(align=True)
        label_row(preference.behavior, 'sort_modifiers', left.row(align=True), toggle=True)

        if preference.behavior.sort_modifiers:
            row = left.row(align=True)
            row.alignment = 'RIGHT'
            split = left.split(align=True, factor=0.85)

            row = split.row(align=True)
            for type in modifier.sort_types:
                icon = F'MOD_{type}'
                if icon == 'MOD_WEIGHTED_NORMAL':
                    icon = 'MOD_NORMALEDIT'
                elif icon == 'MOD_SIMPLE_DEFORM':
                    icon = 'MOD_SIMPLEDEFORM'
                elif icon == 'MOD_DECIMATE':
                    icon = 'MOD_DECIM'
                elif icon == 'MOD_WELD':
                    icon = 'AUTOMERGE_OFF'
                elif icon == 'MOD_UV_PROJECT':
                    icon = 'MOD_UVPROJECT'
                elif icon == 'MOD_NODES':
                    icon = 'GEOMETRY_NODES'
                row.prop(preference.behavior, F'sort_{type.lower()}', text='', icon=icon)

            row = split.row(align=True)
            row.scale_x = 1.5
            row.popover('BC_PT_sort_last', text='', icon='SORT_ASC')

        left.separator()
        label_row(preference.behavior, 'keep_modifiers', left.row(align=True), toggle=True)

        if preference.behavior.keep_modifiers:
            # row = layout.row(align=True)
            row = left.row(align=True)
            row.alignment = 'LEFT'
            row.prop(preference.behavior, 'keep_bevel', text='', icon='MOD_BEVEL')
            row.prop(preference.behavior, 'keep_solidify', text='', icon='MOD_SOLIDIFY')
            row.prop(preference.behavior, 'keep_array', text='', icon='MOD_ARRAY')
            if bpy.app.version[:2] >= (2, 82):
                row.prop(preference.behavior, 'keep_weld', text='', icon='AUTOMERGE_OFF')
            row.prop(preference.behavior, 'keep_mirror', text='', icon='MOD_MIRROR')
            row.prop(preference.behavior, 'keep_screw', text='', icon='MOD_SCREW')
            row.prop(preference.behavior, 'keep_lattice', text='', icon='MOD_LATTICE')

        left.separator()

        #right = box_split.column(align=True)
        if bpy.app.version[:2] >= (2, 91):

            if preference.behavior.keep_modifiers:
                left.separator()
                left.separator()

            left.separator()
            label_row(preference.behavior, 'boolean_solver', left.row())
            left.separator()

    column.separator()

    box = column.box()
    header(preference, box, 'behavior_shape')

    # label_row(preference.behavior, 'quick_execute', layout.row())
    if preference.expand.behavior_shape:
        box = column.box()
        box_split = box.split(align=True, factor=0.5)

        left = box_split.column(align=True)

        label_row(preference.behavior, 'orient_method', left.row())

        left.separator()
        label_row(preference.behavior, 'auto_smooth', left.row(), toggle=True)
        label_row(preference.behavior, 'apply_scale', left.row(), toggle=True)
        label_row(preference.behavior, 'apply_slices', left.row(), toggle=True)
        label_row(preference.behavior, 'cutter_uv', left.row(), label='Cutter UVs', toggle=True)
        label_row(preference.behavior, 'auto_ortho', left.row(), toggle=True)
        label_row(preference.behavior, 'ortho_view_align', left.row(), toggle=True)

        right = box_split.column(align=True)
        right.separator()
        label_row(preference.behavior, 'orient_active_edge', right.row(), label='Use Active Edge', toggle=True)
        label_row(preference.behavior, 'show_shape', right.row(), toggle=True)
        label_row(preference.behavior, 'hide_make_shapes', right.row(), toggle=True)
        label_row(preference.behavior, 'surface_extract', right.row(), label='Surface Extract', toggle=True)
        label_row(preference.behavior, 'persistent_taper', right.row(), toggle=True)
        label_row(preference.behavior, 'accucut', right.row(), toggle=True)
        label_row(preference.behavior, 'join_flip_z', right.row(), toggle=True)
        #label_row(preference.behavior, 'draw_line', right.row(), toggle=True)
        #label_row(preference.behavior, 'recut', right.row(), toggle=True)
        label_row(preference.behavior, 'join_exact', right.row(), toggle=True)

    # start behavior, invoke behavior, init behavior
    split = layout.split()
    left = split.column()
    label_row(preference.behavior, 'parent_shape', left.row(), toggle=True)

    right = split.column()
    label_row(preference.behavior, 'show_wire', right.row(), toggle=True)
    #label_row(preference.behavior, 'use_dpi_factor', right.row(), label='Use DPI Factoring', toggle=True)
