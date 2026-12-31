#include <flutter/dart_project.h>
#include <flutter/flutter_view_controller.h>
#include <flutter_windows.h>
#include <windows.h>

#include "flutter_window.h"
#include "utils.h"

int APIENTRY wWinMain(_In_ HINSTANCE instance, _In_opt_ HINSTANCE prev,
                      _In_ wchar_t *command_line, _In_ int show_command) {
  // Attach to console when present (e.g., 'flutter run') or create a
  // new console when running with a debugger.
  if (!::AttachConsole(ATTACH_PARENT_PROCESS) && ::IsDebuggerPresent()) {
    CreateAndAttachConsole();
  }

  // Initialize COM, so that it is available for use in the library and/or
  // plugins.
  ::CoInitializeEx(nullptr, COINIT_APARTMENTTHREADED);

  flutter::DartProject project(L"data");

  std::vector<std::string> command_line_arguments =
      GetCommandLineArguments();

  project.set_dart_entrypoint_arguments(std::move(command_line_arguments));

  FlutterWindow window(project);
  // 1040 x 680 (logical pixels), centred on the primary screen's work area.
  const int width = 1040, height = 680;
  HMONITOR monitor = ::MonitorFromPoint(POINT{0, 0}, MONITOR_DEFAULTTOPRIMARY);
  MONITORINFO info{};
  info.cbSize = sizeof(info);
  double scale = FlutterDesktopGetDpiForMonitor(monitor) / 96.0;
  if (scale <= 0) scale = 1.0;
  int x = 10, y = 10;
  if (::GetMonitorInfo(monitor, &info)) {
    const double work_w = (info.rcWork.right - info.rcWork.left) / scale;
    const double work_h = (info.rcWork.bottom - info.rcWork.top) / scale;
    x = static_cast<int>(info.rcWork.left / scale + (work_w - width) / 2);
    y = static_cast<int>(info.rcWork.top / scale + (work_h - height) / 2);
    if (x < 0) x = 0;
    if (y < 0) y = 0;
  }
  Win32Window::Point origin(x, y);
  Win32Window::Size size(width, height);
  if (!window.Create(L"Steam Idle Automation Setup", origin, size)) {
    return EXIT_FAILURE;
  }
  window.SetQuitOnClose(true);

  ::MSG msg;
  while (::GetMessage(&msg, nullptr, 0, 0)) {
    ::TranslateMessage(&msg);
    ::DispatchMessage(&msg);
  }

  ::CoUninitialize();
  return EXIT_SUCCESS;
}
