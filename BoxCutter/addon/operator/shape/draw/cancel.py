from ..... utility import addon, method_handler
from .. import utility
from .. utility import statusbar
# from .. utility import statusbar
# from ... utility import shape
# from .. draw import prop

# from .... property import prop


def operator(op, context):
    wm = context.window_manager
    bc = context.scene.bc

    bc.__class__.operator = None
    bc.__class__.shader = None

    bc.running = False
    statusbar.remove()

    op.cancelled = True

    op.update()

    op.geo['indices']['extrusion'].clear()

    if op.datablock['overrides']:
        utility.data.restore_overrides(op, clear=True)

    hops = getattr(wm, 'Hard_Ops_material_options', False)
    if hops and hops.active_material:
        for obj in op.datablock['targets']:
            obj.data.materials.clear()

            for mat in op.existing[obj]['materials']:
                obj.data.materials.append(mat)

    method_handler(utility.data.clean, (op, context, True))

    for obj, flags, old_name, old_mods in reversed(getattr(op, 'smooth_backup', [])):
        for mod in list(obj.modifiers):
            if mod.name not in old_mods and mod.type == 'NODES' and mod.node_group and mod.node_group.get('bc_smooth_53'):
                obj.modifiers.remove(mod)
        obj.auto_smooth_modifier = old_name
        if len(obj.data.polygons) == len(flags):
            obj.data.polygons.foreach_set('use_smooth', flags)
            obj.data.update()
    op.smooth_backup = []
    op.report({'INFO'}, '已取消')

    return {'CANCELLED'}
