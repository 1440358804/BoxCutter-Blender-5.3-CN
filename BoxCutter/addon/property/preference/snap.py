import bpy

from bpy.types import PropertyGroup
from bpy.props import *

from ... property.utility import names

last_grid_unit = 0
def even_grid_units(snap, context):
    global last_grid_unit

    if not last_grid_unit:
        last_grid_unit = snap.grid_units

    if snap.grid_units != 0 and snap.grid_units % 2 != 0:
        if last_grid_unit <= snap.grid_units:
            snap['grid_units'] = snap.grid_units + 1
        else:
            snap['grid_units'] = snap.grid_units - 1

    last_grid_unit = snap.grid_units


def enable_snap_grid(snap, context):
    enable_snap(snap, snap.grid)

    if not snap.grid and not snap.incremental:
        snap['increment_lock'] = False


def enable_incremental(snap, context):
    enable_snap(snap, snap.incremental)

    if not snap.grid and not snap.incremental:
        snap['increment_lock'] = False

    if snap.incremental:
        snap.mesh_element = "NONE"


def enable_snap_lock(snap, context):
    enable_snap(snap, snap.increment_lock)

    if not snap.incremental:
        snap.grid = snap.increment_lock


def enable_snap_verts(snap, context):
    enable_snap(snap, snap.verts)


def enable_snap_edges(snap, context):
    enable_snap(snap, snap.edges)


def enable_snap_faces(snap, context):
    enable_snap(snap, snap.faces)


def enable_snap(snap, prop):
    if not snap.enable and prop:
        snap.enable = True

    if not snap.incremental and not snap.grid and not snap.verts and not snap.edges and not snap.faces:
        snap.enable = False


def toggle_dot_show_subdivision(snap, context):
    bc = context.scene.bc

    if bc.snap.operator and hasattr(bc.snap.operator, 'grid_handler'):
        grid_handler = bc.snap.operator.grid_handler
        grid_handler.draw_dots_wire = snap.dot_show_subdivision
        grid_handler.create_dots()


def enabled_mode(snap):
    return snap.enable_edit if bpy.context.mode == 'EDIT_MESH' else snap.enable_object


def mode(snap, value):
    if bpy.context.mode == 'EDIT_MESH':
        snap.enable_edit = value
    else:
        snap.enable_object = value

def mesh_element(snap, _):
    if snap.mesh_element != 'NONE':
        snap['incremental'] = False
        snap['enable'] = False

class bc(PropertyGroup):
    enable_object: BoolProperty()
    enable_edit: BoolProperty()

    enable: BoolProperty(
        name = '吸附',
        description = '\n 按住 CTRL 时的吸附点',
        get = enabled_mode,
        set = mode,
        default = False)

    incremental: BoolProperty(
        name = '增量吸附',
        description = '\n 吸附到增量',
        update = enable_incremental,
        default = False)

    increment: FloatProperty(
        name = '吸附步长',
        description = '\n 吸附增量大小',
        subtype = 'DISTANCE',
        unit = 'LENGTH',
        min = 0.0,
        default = 0.25)

    increment_lock: BoolProperty(
        name = '增量锁定',
        description = '\n 不按住 CTRL 的情况下的吸附增量/网格',
        update = enable_snap_lock,
        default = False)

    angle_lock: BoolProperty(
        name = '角度锁定',
        description = '\n 不按住 CTRL 的情况下的吸附角度锁定',
        default = True)

    mesh_element: EnumProperty(
        name = '网格元素',
        description = '\n 挤出/偏移到网格元素',
        items = [
            ('NONE', '已禁用', ''),
            ('VERT', '顶点', '吸附到最近的顶点'),
            ('EDGE', '边', '吸附到边上最近点'),
            ('EDGE_CENTER', '边中点', '吸附到边中点'),
            ('FACE', '面', '吸附到面上最近点'),
        ],
        update = mesh_element,
        default = 'NONE')

    mesh_element_exact: BoolProperty(
        name = '自动精确',
        description = '\n 在吸附到元素时自动切换到精确求解器',
        default = True)

    # smart_grid_increment: IntProperty(
    #     name = 'Smart Grid Increment Amount',
    #     description = 'Smart Grid increment amount',
    #     min = 2,
    #     soft_max = 50,
    #     max = 100,
    #     default =5)

    # snap_smart_grid: BoolProperty(
    #     name = 'Snap Smart Grid',
    #     description = 'Snap to face grid',
    #     default = False)

    grid: BoolProperty(
        name = '吸附到网格',
        description = '\n 显示并吸附到网格',
        update = enable_snap_grid,
        default = False)

    grid_units: IntProperty(
        name = '网格跨度',
        description = '\n 要显示的网格行和列的数量。',
        update = even_grid_units,
        min = 0,
        soft_max = 20,
        max = 1000,
        default = 10)

    static_grid: BoolProperty(
        name = '静态网格',
        description = '\n 网格吸附工具行为',
        # update = enable_snap_grid,
        default = False)

    static_dot: BoolProperty(
        name = '静态点',
        description = '\n 点吸附工具行为',
        # update = enable_snap_grid,
        default = False)

    # grid_type: EnumProperty(
    #     name = 'Grid type',
    #     description = 'Type of grid to use',
    #     items = [
    #         ('CLASSIC', 'Infinite', ''),
    #         ('STATIC', 'Static','')],
    #     default = 'CLASSIC')

    # dot_type: EnumProperty(
    #     name = 'Dot type',
    #     description = 'Type of dots to use',
    #     items = [
    #         ('CLASSIC', 'Dynamic', ''),
    #         ('STATIC', 'Static','')],
    #     default = 'CLASSIC')

    adaptive: BoolProperty(
        name = '自适应',
        description = '\n 更新网格方向以匹配鼠标下的面',
        default = False)

    grid_relative_size: BoolProperty(
        name = '网格相对大小',
        description = '\n 当适用时，相对于目标的网格大小',
        default = False)

    verts: BoolProperty(
        name = '吸附到顶点',
        description = '\n 吸附到顶点',
        update = enable_snap_verts,
        default = True)

    edges: BoolProperty(
        name = '吸附到边',
        description = '\n 吸附到边缘中点',
        update = enable_snap_edges,
        default = True)

    faces: BoolProperty(
        name = '吸附到面',
        description = '\n 吸附到面中心',
        update = enable_snap_faces,
        default = True)

    fade_distance: FloatProperty(
        name = '渐隐距离',
        description = '\n 渐隐吸附点的距离',
        soft_min = 0.1,
        soft_max = 10,
        subtype = 'DISTANCE',
        unit = 'LENGTH',
        default = 1.4)

    rotate_angle: IntProperty(
        name = names['rotate_angle'],
        description = '\n 旋转时的吸附角度',
        min = 1,
        soft_max = 90,
        max = 360,
        subtype = 'ANGLE',
        default = 15)

    ngon_angle: IntProperty(
        name = names['ngon_angle'],
        description = '\n 使用多边形时的吸附角度',
        min = 1,
        soft_max = 45,
        max = 180,
        subtype = 'ANGLE',
        default = 15)

    draw_line_angle: IntProperty(
        name = names['draw_line_angle'],
        description = '\n 使用绘制线时的吸附角度',
        min = 1,
        soft_max = 45,
        max = 180,
        subtype = 'ANGLE',
        default = 15)

    ngon_previous_edge: BoolProperty(
        name = names['ngon_previous_edge'],
        description = '\n 相对于上一条边计算吸附角度。',
        default = False)

    dot_preview: BoolProperty(
        name = '点预览',
        description = '启用点对齐预览',
        default = False)

    dot_preview_scale: FloatProperty(
        name = '预览比例',
        description = '与点的对齐预览的比例倍增器',
        default = 3)

    dot_show_subdivision: BoolProperty(
        name = '显示细分',
        description = '显示细分面（仅限静态）线框，带点',
        update = toggle_dot_show_subdivision,
        default = False)

    dot_dot_snap: BoolProperty(
        name = '点对点吸附',
        description = '在绘制带点时吸附到点（仅限静态）',
        default = False)

    dot_alt_draw: BoolProperty(
        name = 'Alt 绘制',
        description = '启用带点的 Alt 绘图（仅限静态）',
        default = False)

    toggle_ortho_grid: BoolProperty(
        name = '切换网格覆盖',
        description = '切换侧视网格覆盖',
        default = False)

    toggle_floor: BoolProperty(
        name = '切换地面覆盖',
        description = '切换地面网格覆盖',
        default = False)

    front_draw: BoolProperty(
        name = '始终在前',
        description = '始终将网格绘制在其他对象前面',
        default = False)

    auto_transparency: BoolProperty(
        name = '自动透明度',
        description = '切割时使网格更加透明',
        default = True)

