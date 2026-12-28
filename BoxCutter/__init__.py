'''
Copyright (C) 2015-2020 Team C All Rights Reserved

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program.  If not, see <http://www.gnu.org/licenses/>.
'''

# 2026-12-11: Blender 5.3 compatibility and Simplified Chinese UI, v0.0.1.
# UI terms also adapted from the local BoxCutter 7.20 7.1 CNUS glossary.
bl_info = {
    'name': 'BoxCutter 720.3.2（Blender 5.3 中文适配版）',
    'description': 'BoxCutter 720.3.2 · Blender 5.3 中文适配版 v0.0.1',
    'author': 'AR, MX, proxe, Neerhom',
    'version': (7, 20, 3),
    'blender': (5, 3, 0),
    'location': 'View3D',
    'wiki_url': 'https://boxcutter-manual.readthedocs.io/',
    'category': '3D View'}

from . import addon


def register():
    addon.register()


def unregister():
    addon.unregister()
