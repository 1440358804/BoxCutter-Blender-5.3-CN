"""Use Blender 5.3's modifier API. Blender validates stack constraints."""


def mod_move_to_index(mod, index, force=False):
    stack = mod.id_data.modifiers
    src = stack.find(mod.name)
    dest = min(max(index, 0), len(stack) - 1)
    if src < 0 or src == dest:
        return 'Modifier already at limit'
    try:
        stack.move(src, dest)
    except RuntimeError as exc:
        return str(exc)


def mod_move_up(mod, force=False):
    return mod_move_to_index(mod, mod.id_data.modifiers.find(mod.name) - 1, force)


def mod_move_down(mod, force=False):
    return mod_move_to_index(mod, mod.id_data.modifiers.find(mod.name) + 1, force)
