#include <flutter/dart_project.h>
#include <flutter/flutter_view_controller.h>
#include <windows.h>

#include <string>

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
  Win32Window::Point origin(40, 40);
  Win32Window::Size size(1360, 840);
  // Window title: "Steam Idle Automation v2.8.0 (Flutter/Dart)". The version
  // comes from pubspec.yaml / --build-name (kept equal to kAppVersion).
#if defined(FLUTTER_VERSION_MAJOR) && defined(FLUTTER_VERSION_MINOR) && defined(FLUTTER_VERSION_PATCH)
  const std::wstring title = L"Steam Idle Automation v" +
                             std::to_wstring(FLUTTER_VERSION_MAJOR) + L"." +
                             std::to_wstring(FLUTTER_VERSION_MINOR) + L"." +
                             std::to_wstring(FLUTTER_VERSION_PATCH) + L" (Flutter/Dart)";
#else
  const std::wstring title = L"Steam Idle Automation (Flutter/Dart)";
#endif
  if (!window.Create(title, origin, size)) {
    return EXIT_FAILURE;
  }
  window.SetQuitOnClose(true);

  ::MSG msg;
  while (::GetMessage(&msg, nullptr, 0, 0)) {
    ::TranslateMessage(&msg);
    ::DispatchMessage(&msg);
  }

  ::CoUninitialize();
  ::ExitProcess(EXIT_SUCCESS);
  return EXIT_SUCCESS;
}
