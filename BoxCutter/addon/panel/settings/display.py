from ...zh_ui import zh as _zh
import bpy

from bpy.types import Panel, Operator

from .... utility import addon, tool
from ... sound import time_code
from ... property.utility import names


class BC_PT_display_settings(Panel):
    bl_label = '显示'
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'BoxCutter'
    bl_parent_id = 'BC_PT_settings'
    bl_options = {'DEFAULT_CLOSED'}

    @classmethod
    def poll(cls, context):
        active = tool.active()
        return active and active.idname == tool.name and context.region.type == 'UI'


    def draw(self, context):
        preference = addon.preference()
        layout = self.layout

        # self.label_row(layout.row(), preference.snap, 'fade_distance', label='Fade Distance')
        self.label_row(layout.row(), preference.display, 'dots', '显示点')

        self.label_row(layout.row(), preference.display, 'simple_pie', label='Simple Pie')
        self.label_row(layout.row(), preference.display, 'simple_topbar')
        self.label_row(layout.row(), preference.display, 'simple_helper', label='Simple Helper')
        self.label_row(layout.row(), preference.display, 'grid_mode')

        self.label_row(layout.row(), preference.display, 'wire_only')

        self.label_row(layout.row(), preference.display, 'show_shape_wire')
        if preference.display.wire_only:
            self.label_row(layout.row(), preference.display, 'thick_wire')
            self.label_row(layout.row(), preference.display, 'wire_size_factor', '线宽倍数')

        layout.row().label(text='渐隐')
        self.label_row(layout.row(), preference.display, 'shape_fade_time_in', '  进入')

        if preference.display.shape_fade_time_out not in time_code:
            self.label_row(layout.row(), preference.display, 'shape_fade_time_out', '  退出')

        else:
            row = layout.row(align=True)
            row.label(text='退出')
            row.operator('bc.display_fade_prev', icon='REW', text='')
            row.prop(preference.display, 'shape_fade_time_out', text='')
            row.operator('bc.display_fade_next', icon='FF', text='')

        self.label_row(layout.row(), preference.display, 'shape_fade_time_out_extract', '  提取退出')

        if preference.display.shape_fade_time_out in time_code.keys():
            self.label_row(layout.row(), preference.display, 'sound_volume', '音量')
            self.label_row(layout.row(), bpy.context.preferences.system, 'audio_device', '音频设备')

    def label_row(self, row, path, prop, label=''):
        row.label(text=_zh(label if label else names[prop]))
        row.prop(path, prop, text='')


class BC_OT_display_fade_next(Operator):
    bl_idname = 'bc.display_fade_next'
    bl_label = '下一个'
    bl_category = 'BoxCutter'
    bl_description = '下一个声音'
    bl_options = {'INTERNAL'}


    def execute(self, context):
        func = lambda a, b: a + b
        fade_scroll(func)

        return{'FINISHED'}


class BC_OT_display_fade_prev(Operator):
    bl_idname = 'bc.display_fade_prev'
    bl_label = '上一个'
    bl_category = 'BoxCutter'
    bl_description = '前一个声音'
    bl_options = {'INTERNAL'}


    def execute(self, context):
        func = lambda a, b: a - b
        fade_scroll(func)

        return{'FINISHED'}


def fade_scroll(func):
    preference = addon.preference()
    _list = sorted(time_code.keys())
    index = func(_list.index(preference.display.shape_fade_time_out), 1) % len(_list)
    preference.display.shape_fade_time_out = _list[index]
