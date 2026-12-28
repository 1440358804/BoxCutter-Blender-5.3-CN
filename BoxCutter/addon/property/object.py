import bpy

from bpy.types import PropertyGroup, Object
from bpy.props import *

from . utility import names
from .. operator.shape.utility import change


def sync_state(option, context):
    option.solidify_state = option.solidify


class option(PropertyGroup):
    target: PointerProperty(type=Object)
    shape: BoolProperty()
    slice: BoolProperty()
    applied: BoolProperty()
    applied_cycle: BoolProperty()
    inset: BoolProperty()
    copy: BoolProperty()

    array: BoolProperty()

    array_circle: BoolProperty(
        name = names['array_circle'],
        description = '环形阵列',
        update = change.array_circle,
        default = False)

    array_axis: EnumProperty(
        name = names['array_axis'],
        description = '默认轴',
        items = [
            ('X', 'X', '\n X 轴'),
            ('Y', 'Y', '\n Y 轴'),
            ('Z', 'Z', '\n Z 轴')],
        default = 'X')

    solidify: BoolProperty(update=sync_state)
    solidify_state: BoolProperty()
    bevel: BoolProperty()
    mirror: BoolProperty()
