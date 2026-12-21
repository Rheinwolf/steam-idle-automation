"""Does this process render through the GPU? (no Qt needed)

Overlays like MSI Afterburner / RivaTuner (RTSS) hook the *presenting* of a
Direct3D, OpenGL or Vulkan frame. A program that never creates such a device
never shows the overlay. Qt Widgets paint in software (raster).

Merely *loaded* Direct3D libraries say nothing: Qt6Gui.dll links d3d11, d3d12
and dxgi, and the Windows platform plugin links d3d9 (to read the GPU name),
so they are in every Qt process, unused. What does show real rendering is the
library that only comes in once a device exists:

* the graphics driver's user-mode part (NVIDIA ``nvwgf2umx``/``nvd3dumx``/
  ``nvoglv64``, AMD ``amdxx64``/``aticfx64``…, Intel ``igd10iumd64``…), or
  ``d3d10warp.dll`` (Microsoft's software GPU, used on machines without one),
* ``D3D12Core.dll`` (loaded by D3D12CreateDevice),
* ``opengl32.dll``, ``vulkan-1.dll``, ANGLE's ``libEGL``/``libGLESv2``.

On Linux ``libGL``/``libEGL`` are linked into QtGui itself, so the check only
means something on Windows.
"""
from __future__ import annotations

import os
import sys
from typing import Iterable

# Libraries that are only loaded once something really renders through the GPU.
GPU_RENDER_DLLS = (
    "opengl32.dll", "vulkan-1.dll", "libglesv2.dll", "libegl.dll", "d3d12core.dll", "d3d10warp.dll",
    # NVIDIA
    "nvwgf2umx.dll", "nvwgf2um.dll", "nvd3dumx.dll", "nvd3dum.dll", "nvoglv64.dll", "nvoglv32.dll",
    # AMD
    "amdxx64.dll", "amdxc64.dll", "aticfx64.dll", "atidxx64.dll", "atiumd64.dll", "atioglxx.dll", "amdvlk64.dll",
    # Intel
    "igd10iumd64.dll", "igd12umd64.dll", "igdumdim64.dll", "ig9icd64.dll", "igxelpicd64.dll", "igvk64.dll",
)
# Linked by Qt itself or loaded by Windows into plain desktop programs: shown, never an error.
SYSTEM_GRAPHICS_DLLS = ("d3d9.dll", "d3d11.dll", "d3d12.dll", "dxgi.dll", "d2d1.dll", "dcomp.dll")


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
    """Loaded libraries that mean a GPU device was created (empty list = overlay-safe)."""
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
