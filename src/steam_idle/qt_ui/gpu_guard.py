"""Which graphics libraries does this process have loaded? (no Qt needed)

Overlays like MSI Afterburner / RivaTuner (RTSS) hook the *presenting* of a
Direct3D, OpenGL or Vulkan frame. A program that never creates such a device
never gets the overlay. Qt Widgets paint in software (raster), so the only
graphics library that matters must not even be loaded by our own code:

* ``opengl32.dll`` / ``vulkan-1.dll`` / ``d3d9.dll`` / ``d3d12.dll`` – loaded
  only when something renders through them (QOpenGLWidget, Qt Quick, …).
* ``d3d11.dll`` / ``dxgi.dll`` – Windows itself loads these into many plain
  desktop programs (DWM, text rendering, the Mica backdrop), so they are
  reported but not counted as a problem.

On Linux ``libGL``/``libEGL`` are linked into QtGui itself and say nothing about
rendering, so the check only means something on Windows.
"""
from __future__ import annotations

import os
import sys
from typing import Iterable

# Rendering libraries whose presence means "something draws through the GPU".
GPU_RENDER_DLLS = ("opengl32.dll", "vulkan-1.dll", "d3d9.dll", "d3d12.dll", "d3d12core.dll",
                   "libglesv2.dll", "libegl.dll", "nvoglv64.dll", "atioglxx.dll", "ig9icd64.dll")
# Loaded by Windows into ordinary desktop programs too: shown, never an error.
SYSTEM_GRAPHICS_DLLS = ("d3d11.dll", "dxgi.dll", "d2d1.dll", "dcomp.dll", "d3d10warp.dll")


def loaded_modules() -> list[str]:
    """File names (lower case) of every library loaded into this process."""
    if sys.platform == "win32":
        return _windows_modules()
    names: set[str] = set()
    try:
        with open(f"/proc/{os.getpid()}/maps", encoding="utf-8", errors="replace") as fh:
            for line in fh:
                parts = line.split()
                if len(parts) >= 6 and "/" in parts[-1]:
                    names.add(os.path.basename(parts[-1]).lower())
    except OSError:
        pass
    return sorted(names)


def _windows_modules() -> list[str]:
    import ctypes
    from ctypes import wintypes

    psapi = ctypes.WinDLL("psapi", use_last_error=True)
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel32.GetCurrentProcess.restype = wintypes.HANDLE
    psapi.EnumProcessModules.argtypes = [wintypes.HANDLE, ctypes.POINTER(wintypes.HMODULE),
                                         wintypes.DWORD, ctypes.POINTER(wintypes.DWORD)]
    psapi.GetModuleFileNameExW.argtypes = [wintypes.HANDLE, wintypes.HMODULE, wintypes.LPWSTR, wintypes.DWORD]
    proc = kernel32.GetCurrentProcess()
    count = 1024
    while True:
        arr = (wintypes.HMODULE * count)()
        needed = wintypes.DWORD()
        if not psapi.EnumProcessModules(proc, arr, ctypes.sizeof(arr), ctypes.byref(needed)):
            return []
        n = needed.value // ctypes.sizeof(wintypes.HMODULE)
        if n <= count:
            break
        count = n
    buf = ctypes.create_unicode_buffer(1024)
    names = []
    for i in range(n):
        if psapi.GetModuleFileNameExW(proc, arr[i], buf, 1024):
            names.append(os.path.basename(buf.value).lower())
    return sorted(set(names))


def gpu_render_modules(modules: Iterable[str] | None = None) -> list[str]:
    """The loaded libraries that mean GPU rendering (empty list = overlay-safe)."""
    mods = loaded_modules() if modules is None else [m.lower() for m in modules]
    return sorted(m for m in mods if m in GPU_RENDER_DLLS)


def system_graphics_modules(modules: Iterable[str] | None = None) -> list[str]:
    mods = loaded_modules() if modules is None else [m.lower() for m in modules]
    return sorted(m for m in mods if m in SYSTEM_GRAPHICS_DLLS)


def qt_render_backend() -> str:
    """How Qt paints this window: 'raster' for Qt Widgets without OpenGL/RHI."""
    forced = os.environ.get("QT_WIDGETS_RHI", "").strip()
    if forced and forced != "0":
        return "rhi (" + (os.environ.get("QT_WIDGETS_RHI_BACKEND") or "auto") + ")"
    return "raster"
