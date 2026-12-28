import bpy

from bpy.types import Operator
from bpy.props import BoolProperty

from .. import toolbar
from ... utility import tool, addon


class BC_OT_tool_activate(Operator):
    bl_idname = 'bc.tool_activate'
    bl_label = '激活 BoxCutter'
    bl_description = '激活 BoxCutter'

    swap_tools: BoolProperty(
        name = '交换工具',
        description = '\n 允许快捷键交换 BC/Hops 活动工具',
        default = True)


    def execute(self, context):
        preference = addon.preference()

        if preference.keymap.enable_toolsettings:
            context.space_data.show_region_tool_header = True
            context.space_data.show_region_header = True

        # if preference.cursor:
        #     context.window_manager.gizmo_group_type_ensure('bc.gizmogroup')
        #     context.window_manager.gizmo_group_type_ensure('bc.gridgizmo')

        if tool.active().idname != addon.name:
            is_active = tool.activate()

            if not is_active:
                self.report({'INFO'}, '当前模式不支持激活 BoxCutter。')

                return {'CANCELLED'}

            toolbar.change_prop(context, 'mode', 'CUT')

            self.report({'INFO'}, '已启用 BoxCutter')

            context.workspace.tools.update()

            return {'FINISHED'}

        elif self.swap_tools and addon.hops() and not preference.keymap.enable_surface_toggle:
            tool.activate_by_id(context, 'VIEW_3D', 'Hops')

            self.report({'INFO'}, '已启用 Hard Ops')

            return {'FINISHED'}

        elif preference.keymap.enable_surface_toggle:
            # if preference.transform_gizmo:
            #     context.window_manager.gizmo_group_type_ensure('bc.transformgizmogroup')

            if preference.surface == 'OBJECT':
                preference.surface = 'CURSOR'
                preference.cursor = True
                # context.window_manager.gizmo_group_type_ensure('bc.gizmogroup')
                # context.window_manager.gizmo_group_type_ensure('bc.gridgizmo')

            else:
                preference.surface = 'OBJECT'
                preference.cursor = False
                # context.window_manager.gizmo_group_type_unlink_delayed('bc.gizmogroup')
                # context.window_manager.gizmo_group_type_unlink_delayed('bc.gridgizmo')

            if preference.surface == 'OBJECT':
                self.report({'INFO'}, '从物体表面绘制')

            else:
                self.report({'INFO'}, '从游标绘制')

            context.workspace.tools.update()

            return {'FINISHED'}

        else:
            return {'PASS_THROUGH'}
