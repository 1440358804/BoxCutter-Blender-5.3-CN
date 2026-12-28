import bpy

from bpy.types import Operator
from bpy.props import StringProperty, BoolProperty

from ... __init__ import bl_info


class BC_OT_help_link(Operator):
    bl_idname = 'bc.help_link'
    bl_label = '访问文档网站'
    bl_description = '\n Ctrl - HopsCutter Discord 社区\n\nShift - Box 文档'

    url: StringProperty(
        name = '帮助 URL',
        description = 'BoxCutter 帮助 URL 访问',
        default = bl_info['wiki_url'])

    use_url: BoolProperty(default=False)


    def invoke(self, context, event):
        use_url = False
        if event.ctrl and not self.use_url:
            self.url = 'https://discord.gg/ySRW6u9'
            use_url = True
        if event.shift and not self.use_url:
            self.url = bl_info['wiki_url']
            use_url = True
        elif self.use_url:
            use_url = True

        if not use_url:
            bpy.ops.wm.call_panel(name='BC_PT_help', keep_open=True)
            return {"FINISHED"}

        bpy.ops.wm.url_open(url=self.url)

        return {"FINISHED"}
