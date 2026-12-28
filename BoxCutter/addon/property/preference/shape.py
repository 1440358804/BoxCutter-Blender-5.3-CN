import bpy

from bpy.types import PropertyGroup
from bpy.props import *

from . utility import update, header, label_split, label_row
# from ... import toolbar
from ... operator.shape.utility import change
from ... property.utility import names


def taper_display(option, context):
    if option.taper == 1.0:
        option.taper = 0.75
    else:
        option.taper = 1.0


class bc(PropertyGroup):
    offset: FloatProperty(
        name = names['offset'],
        description = 'Shape offset along z 轴',
        update = change.offset,
        precision = 3,
        subtype = 'DISTANCE',
        unit = 'LENGTH',
        default = 0.005)

    lazorcut_limit: FloatProperty(
        name = names['lazorcut_limit'],
        description = '\n 形状在触发贯穿切割前必须达到的最小厚度',
        precision = 3,
        subtype = 'DISTANCE',
        unit = 'LENGTH',
        default = 0.005)

    lazorcut_depth: FloatProperty(
        name = names['lazorcut_depth'],
        description = '扩展在使用 Accucut（行为）贯穿切割时切割体的深度',
        precision = 3,
        min = 0,
        subtype = 'DISTANCE',
        unit = 'LENGTH',
        default = 0.0)

    auto_depth: BoolProperty(
        name = names['auto_depth'],
        description = '\n 自动以一定深度进行挤出',
        default = False)

    auto_depth_large: BoolProperty(
        name = names['auto_depth_large'],
        description = '\n 选择更大的深度（自动深度）',
        default = False)

    auto_depth_custom_proportions: BoolProperty(
        name = names['auto_depth_custom_proportions'],
        description = '\n 默认情况下约束于自定义形状的比例。（自动深度）',
        default = False)

    auto_depth_multiplier: FloatProperty(
        name = names['auto_depth_multiplier'],
        description = '\n 深度倍增器。（自动深度）',
        min = 0,
        default = 1)

    circle_vertices: IntProperty(
        name = names['circle_vertices'],
        description = '\n 顶点数量',
        update = change.circle_vertices,
        min = 1,
        max = 512,
        soft_max = 64,
        default = 32)

    circle_diameter: FloatProperty(
        name = names['circle_diameter'],
        description = '设置当前绘制圆的直径',
        update = change.circle_diameter,
        subtype = 'DISTANCE',
        min = 0.0001,
        default = 0.0001)

    circle_type: EnumProperty(
        name = '类型',
        description = '\n 圆形类型 \n 修改器 - 默认（倒角基础形状） \n 多边形 - 允许对边缘进行倒角而不是基础 \n 星形 - 在表面位置创建星形。可调因子可用 \n',
        items = [
            ('POLYGON', '多边形', '静态网格圆形'),
            ('MODIFIER', '修改器', '螺旋修改器圆形'),
            ('STAR', '星形', '静态网格星形')],
        default = 'POLYGON')

    circle_star_factor: FloatProperty(
        name = '因子',
        description = '\n 星形因子',
        update = change.circle_vertices,
        min = 0,
        max = 1,
        default = 0.5)

    dimension_x: FloatProperty(
        name = names['dimension_x'],
        description = '设置当前绘制形状的 X 维度',
        update = change.dimensions_xy,
        subtype = 'DISTANCE',
        min = 0.0001,
        default = 0.0001)

    dimension_y: FloatProperty(
        name = names['dimension_y'],
        description = '设置当前绘制形状的 Y 维度',
        update = change.dimensions_xy,
        subtype = 'DISTANCE',
        min = 0.0001,
        default = 0.0001)

    dimension_z: FloatProperty(
        name = names['dimension_z'],
        description = '设置当前绘制形状的 Z 维度',
        update = change.dimension_z,
        subtype = 'DISTANCE',
        min = 0.0001,
        default = 0.0001)

    inset_thickness: FloatProperty(
        name = names['inset_thickness'],
        description = '\n 形状插入厚度（或插入倒角宽度）',
        update = change.inset_thickness,
        precision = 4,
        subtype = 'DISTANCE',
        unit = 'LENGTH',
        default = 0.02)

    solidify_thickness: FloatProperty(
        name = names['solidify_thickness'],
        description = '\n 形状实体化厚度',
        update = change.solidify_thickness,
        subtype = 'DISTANCE',
        unit = 'LENGTH',
        precision = 4,
        default = 0.01)

    solidify_offset: FloatProperty(
        name = names['solidify_offset'],
        description = '\n 形状实体化偏移',
        update = change.solidify_offset,
        subtype = 'DISTANCE',
        unit = 'LENGTH',
        precision = 4,
        default = 0.0)

    bevel_width: FloatProperty(
        name = names['bevel_width'],
        description = '\n 倒角宽度',
        update = change.bevel_width,
        subtype = 'DISTANCE',
        unit = 'LENGTH',
        min = 0,
        precision = 3,
        default = 0.02)

    bevel_segments: IntProperty(
        name = names['bevel_segments'],
        description = '\n 倒角段数',
        update = change.bevel_segments,
        min = 1,
        soft_max = 20,
        max = 100,
        default = 6)

    bevel_segments_default: IntProperty(
        name = names['bevel_segments'],
        description = '\n 倒角段数默认值',
        # update = change.bevel_segments, # TODO: exec set bevel segments
        min = 1,
        soft_max = 20,
        max = 100,
        default = 6)

    bevel_both: BoolProperty(
        name = names['bevel_both'],
        description = '\n 使用权重为前面倒角时的底边倒角',
        update = change.bevel_both,
        default = False)

    quad_bevel: BoolProperty(
        name = names['quad_bevel'],
        description = '\n 使用两个倒角修改器以实现更好的角落拓扑',
        update = change.quad_bevel,
        default = True)

    quad_bevel_segments: IntProperty(
        name = names['bevel_segments'],
        description = '\n 倒角段数',
        #update = change.bevel_segments,
        min = 1,
        soft_max = 20,
        max = 100,
        default = 6)

    quad_bevel_width: FloatProperty(
        name = names['bevel_width'],
        description = '\n 倒角宽度',
        update = change.quad_bevel_width,
        subtype = 'DISTANCE',
        unit = 'LENGTH',
        min = 0,
        precision = 3,
        default = 0.02)

    front_bevel_width: FloatProperty(
        name = names['bevel_width'],
        description = '\n 倒角宽度',
        update = change.bevel_width,
        subtype = 'DISTANCE',
        unit = 'LENGTH',
        min = 0,
        precision = 3,
        default = 0.02)

    front_bevel_segments: IntProperty(
        name = names['bevel_segments'],
        description = '\n 倒角段数',
        #update = change.bevel_segments,
        min = 1,
        soft_max = 20,
        max = 100,
        default = 6)

    straight_edges: BoolProperty(
        name = names['straight_edges'],
        description = '\n 使用一系列倒角修改器在角落提供直边流动',
        update = change.straight_edges,
        default = False)

    rotate_axis: EnumProperty(
        name = names['rotate_axis'],
        description = '默认轴',
        items = [
            ('X', 'X', '\n X 轴'),
            ('Y', 'Y', '\n Y 轴'),
            ('Z', 'Z', '\n Z 轴')],
        default = 'Z')

    mirror_axis: BoolVectorProperty(
        name = names['mirror_axis'],
        description = '镜像轴',
        update = change.mirror_axis,
        size = 3,
        default = (True, False, False))

    mirror_bisect_axis: BoolVectorProperty(
        name = names['mirror_bisect_axis'],
        description = '镜像二分轴',
        update = change.mirror_bisect_axis,
        size = 3,
        default = (False, False, False))

    mirror_flip_axis: BoolVectorProperty(
        name = names['mirror_flip_axis'],
        description = '镜像翻转轴',
        update = change.mirror_flip_axis,
        size = 3,
        default = (False, False, False))

    mirror_gizmo: BoolProperty(
        name = '镜像 控件',
        description = '镜像 控件',
        update = change.mirror_gizmo,
        default = False)

    array_axis: EnumProperty(
        name = names['array_axis'],
        description = '阵列轴',
        update = change.array_axis,
        items = [
            ('X', 'X', '\n X 轴'),
            ('Y', 'Y', '\n Y 轴'),
            ('Z', 'Z', '\n Z 轴')],
        default = 'X')

    array_distance: FloatProperty(
        name = names['array_distance'],
        description = '\n 阵列计数',
        update = change.array_distance,
        default = 0.0)

    array_count: IntProperty(
        name = names['array_count'],
        description = '\n 阵列计数',
        update = change.array_count,
        min = 1,
        soft_max = 32,
        default = 2)

    array_around_cursor: BoolProperty(
        name = names['array_around_cursor'],
        description = '\n 圆形排列时使用 3D 光标',
        default = False)

    cycle_all: BoolProperty(
        name = names['cycle_all'],
        description = '\n 在循环时不要跳过集合中可用的切割体',
        default = True)

    cycle_dimensions: BoolProperty(
        name = names['cycle_dimensions'],
        description = '\n 修改绘制的形状以匹配回忆形状的尺寸',
        default = False)

    wedge: BoolProperty(
        name = names['wedge'],
        description = '\n 楔形形状',
        update = change.wedge,
        default = False)

    wedge_lazorcut: BoolProperty(
        name = names['wedge'],
        description = '\n 设置贯穿切割为比例楔形',
        default = False)

    cyclic: BoolProperty(
        name = '闭合',
        description = '\n 将多边形的最后一点与第一点相连',
        default = True)

    lasso: BoolProperty(
        name = '套索',
        description = '\n 允许套索绘制模式',
        default = False)

    lasso_spacing: FloatProperty(
        name = '套索间距',
        description = '\n 设置套索绘制时点的间距值',
        min = 0,
        subtype = 'DISTANCE',
        default = 0.07)

    wedge_side: EnumProperty(
        name = '楔形侧',
        description = '楔形侧',
        items = [
            ('X+', '+X', '\n +X 轴'),
            ('X-', '- X', '\n - X 轴'),
            ('Y+', '+Y', '\n +Y 轴'),
            ('Y-', '- Y', '\n - Y 轴')],
        default = 'X+')

    lasso_adaptive: BoolProperty(
        name = '自适应',
        description = '\n 计算相对于可见 3D 区域的间距',
        default = True)

    taper_display: BoolProperty(
        name = '锥化',
        description = '\n 锥形',
        update = taper_display,
        default = False)

    taper: FloatProperty(
        name = '锥化',
        description = '\n 锥形量',
        update = change.taper,
        min = 0.0,
        soft_max = 2.0,
        default = 1.0)

    box_grid: BoolProperty(
        name = '网格',
        description = '使用网格',
        update = change.box_grid,
        default = False)

    box_grid_border: BoolProperty(
        name = '边框',
        description = '边框面',
        update = change.box_grid,
        default = True)

    box_grid_divisions: IntVectorProperty(
        name = '划分',
        description = 'X 和 Y 细分',
        subtype = 'XYZ',
        size = 2,
        min = 0,
        update = change.box_grid,
        default = (5, 5))

    box_grid_auto_solidify: BoolProperty(
        name = '自动实体化',
        description = '绘制时自动添加实体化修改器。排除刀具',
        default = True)

    box_grid_fill_back: BoolProperty(
        name = '填充反面',
        description = '填充反面以创建浮动几何体',
        update = change.box_grid,
        default = False)

    wedge_factor: FloatProperty(
        name = '楔形因子',
        description = '\n 楔形相对位置在两侧之间',
        update = change.wedge,
        min = 0,
        max = 1,
        default = 1)

    wedge_width: FloatProperty(
        name = '楔形宽度',
        description = '\n 楔形边缘的相对比例',
        update = change.wedge,
        min = 0,
        default = 1)

    displace: FloatProperty(
        name = '位移',
        description = '\n 位移强度',
        default = 0)

    auto_flip_xy: BoolProperty(
        name = '自动翻转绘制',
        description = '在绘制过程中自动翻转形状，沿 X、Y 或两者方向',
        default = True)

    auto_proportions: BoolProperty(
        name = '自动比例',
        description = '\n 自动约束绘制以符合自定义切割体的比例',
        default = True)

    rotation_by_90: BoolProperty(
        name = '持久旋转（内部）',
        description = '\n 在多次使用之间保持内部旋转',
        default = False)


def draw(preference, context, layout):
    column = layout.column(align=True)

    # transforms
    header(preference, column.box(), 'shape_transforms')

    if preference.expand.shape_transforms:
        box_split = column.box().split(align=True, factor=0.5)

        left = box_split.column(align=True)
        label_row(preference.shape, 'offset', left.row(align=True))
        label_row(preference.shape, 'lazorcut_limit', left.row(align=True))

        left.separator()
        label_row(preference.shape, 'rotation_by_90', left.row(align=True), label='Persistent Rotation (Inside)')
        label_row(preference.shape, 'auto_flip_xy', left.row(), '绘制时自动翻转', toggle=True)
        # label_row(preference.shape, 'array_around_cursor', left.row(), toggle=True)

        right = box_split.column(align=True)
        label_row(preference.shape, 'rotate_axis', right.row(align=True))

    # geometry
    column.separator()
    header(preference, column.box(), 'shape_geometry')

    if preference.expand.shape_geometry:
        box_split = column.box().split(align=True, factor=0.5)

        left = box_split.column(align=True)
        label_split(left, 'Solidify:')
        label_row(preference.shape, 'inset_thickness', left.row(align=True), label='Thickness')
        label_row(preference.shape, 'solidify_thickness', left.row(align=True), label='Inset')

        left.separator()

        label_split(left, 'Array:')
        label_row(preference.shape, 'array_count', left.row(align=True), label='Count')
        label_row(preference.shape, 'array_axis', left.row(align=True), label='Axis')

        left.label(text='')
        left.separator()
        label_row(preference.shape, 'circle_vertices', left.row(align=True))

        left.label(text='')
        label_row(preference.shape, 'taper', left.row(align=True))
        label_row(preference.behavior, 'persistent_taper', left.row(), toggle=True)
        #label_row(preference.behavior, 'keep_lattice_taper', left.row(), toggle=True)

        right = box_split.column(align=True)
        label_split(right, 'Bevel:')
        label_row(preference.shape, 'bevel_width', right.row(align=True), label='Width')
        label_row(preference.shape, 'bevel_segments_default', right.row(align=True), label='Segments')

        if preference.shape.quad_bevel:
            right.separator()
            label_row(preference.shape, 'quad_bevel_width', right.row(align=True), label='Quad Width')
            label_row(preference.shape, 'quad_bevel_segments', right.row(align=True), label='Quad Segments')

        right.separator()
        # label_row(preference.shape, 'straight_edges', right.row(), toggle=True)
        label_row(preference.shape, 'quad_bevel', right.row(), toggle=True)

        label_split(right, 'Lasso:')
        label_row(preference.shape, 'lasso_spacing', right.row(align=True), label='Spacing')
        label_row(preference.shape, 'cyclic', right.row(), label='Cyclic', toggle=True)
        label_row(preference.shape, 'lasso', right.row(), label='Lasso', toggle=True)

    column.separator()
    split = column.split(align=True, factor=0.5)

    left =  split.column(align=True)
    label_row(preference.shape, 'cycle_all', left.row(), '循环所有切割体', toggle=True)

    right =  split.column(align=True)
    #label_row(preference.shape, 'auto_flip_xy', right.row(), 'Auto Flip on Draw', toggle=True)

