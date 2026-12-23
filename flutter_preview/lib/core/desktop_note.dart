import 'dart:async';
import 'dart:ffi';
import 'dart:io';

import 'autostart.dart';
import 'debug_log.dart';

/// A notification of Windows (v4.4.2). It needs an icon next to the clock to come from, so one appears
/// for a moment and goes away again; the permanent icon of the app is a different one.
class DesktopNote {
  DesktopNote._();

  static const Duration stay = Duration(seconds: 25);
  static const int _id = 4402; // told apart from the app's own icon by this number
  static Timer? _gone;

  // NOTIFYICONDATAW on 64-bit Windows
  static const int size = 976;
  static const int _hWnd = 8, _uID = 16, _uFlags = 20, _hIcon = 32, _szTip = 40, _szInfo = 304, _szInfoTitle = 820;
  static const int _dwInfoFlags = 948;

  /// Cuts [text] to the [max] characters Windows shows, never through a character of two halves.
  static List<int> units(String text, int max) {
    var u = text.codeUnits;
    if (u.length <= max) return u;
    var end = max - 1;
    if ((u[end - 1] & 0xFC00) == 0xD800) end--;
    return [...u.take(end), 0x2026]; // …
  }

  static bool show(String title, String text) {
    if (!Platform.isWindows) return false;
    try {
      final window = Autostart.ownWindow();
      if (window == 0) return false;
      final kernel32 = DynamicLibrary.open('kernel32.dll');
      final heap = kernel32.lookupFunction<IntPtr Function(), int Function()>('GetProcessHeap')();
      final alloc = kernel32.lookupFunction<Pointer<Uint8> Function(IntPtr, Uint32, IntPtr),
          Pointer<Uint8> Function(int, int, int)>('HeapAlloc');
      final free = kernel32.lookupFunction<Int32 Function(IntPtr, Uint32, Pointer<Uint8>),
          int Function(int, int, Pointer<Uint8>)>('HeapFree');
      final module = kernel32.lookupFunction<IntPtr Function(Pointer<Void>), int Function(Pointer<Void>)>(
          'GetModuleHandleW')(nullptr);
      final loadIcon = DynamicLibrary.open('user32.dll')
          .lookupFunction<IntPtr Function(IntPtr, IntPtr), int Function(int, int)>('LoadIconW');
      final notify = DynamicLibrary.open('shell32.dll')
          .lookupFunction<Int32 Function(Uint32, Pointer<Uint8>), int Function(int, Pointer<Uint8>)>('Shell_NotifyIconW');

      bool send(int message) {
        final data = alloc(heap, 0x08, size); // zeroed
        if (data == nullptr) return false;
        try {
          void number(int offset, int value) => (data + offset).cast<Uint32>().value = value;
          void words(int offset, String s, int max) {
            final to = (data + offset).cast<Uint16>();
            final u = units(s, max);
            for (var i = 0; i < u.length; i++) {
              to[i] = u[i];
            }
          }

          number(0, size);
          (data + _hWnd).cast<IntPtr>().value = window;
          number(_uID, _id);
          if (message == 0) {
            number(_uFlags, 0x02 | 0x04 | 0x10); // icon, tooltip, balloon
            (data + _hIcon).cast<IntPtr>().value = loadIcon(module, 101); // IDI_APP_ICON
            words(_szTip, 'Steam Idle Automation', 127);
            words(_szInfo, text, 255);
            words(_szInfoTitle, title, 63);
            number(_dwInfoFlags, 1);
          }
          return notify(message, data) != 0;
        } finally {
          free(heap, 0, data);
        }
      }

      _gone?.cancel();
      send(2); // the one before, if it is still there
      final ok = send(0);
      if (ok) _gone = Timer(stay, () => send(2));
      return ok;
    } catch (e) {
      DebugLogger.instance.warn('app', 'notification failed: $e');
      return false;
    }
  }
}
