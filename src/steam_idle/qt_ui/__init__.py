"""Preview of the new Python interface: PySide6 (Qt Widgets) + QFluentWidgets.

Why Qt *Widgets* and not Qt Quick/QML: Widgets draw on the CPU through the
operating system (raster), so no Direct3D/OpenGL/Vulkan swap chain is created
and overlay tools such as MSI Afterburner / RivaTuner do not treat the window
as a game. Qt Quick renders through the GPU and would bring the overlay back.
:mod:`steam_idle.qt_ui.gpu_guard` checks this at runtime and in the tests.

Nothing in here is imported by the classic Tk app; this package must stay
importable without PySide6 installed (the build's self-check imports every
module of ``steam_idle``), so it only imports Qt in its submodules.
"""
