"""A registry in memory with the same methods as ``reg_saves.WindowsRegistry``."""
from steam_idle.reg_saves import Value


class FakeRegistry:
    def __init__(self, keys=None):
        self.names, self.data, self.closed = {}, {}, set()
        for key, values in (keys or {}).items():
            self.make(key)
            for v in values:
                self.write(key, v)

    def _low(self, key):
        low = key.casefold()
        if low in self.closed:
            raise PermissionError(key)
        if low not in self.names:
            raise FileNotFoundError(key)
        return low

    def make(self, key):
        if key.casefold() in self.closed:
            raise PermissionError(key)
        parts = key.split("\\")
        for i in range(1, len(parts) + 1):
            sub = "\\".join(parts[:i])
            self.names.setdefault(sub.casefold(), sub)
            self.data.setdefault(sub.casefold(), {})

    def subkeys(self, key):
        low = self._low(key) + "\\"
        return [n.rsplit("\\", 1)[1] for k, n in self.names.items() if k.startswith(low) and "\\" not in k[len(low):]]

    def values(self, key):
        return list(self.data[self._low(key)].values())

    def modified(self, key):
        return 1000.0 if self._low(key) else 0.0

    def write(self, key, value):
        self.make(key)
        self.data[key.casefold()][value.name.casefold()] = value

    def delete_value(self, key, name):
        del self.data[self._low(key)][name.casefold()]

    def delete_key(self, key):
        low = self._low(key)
        for k in [k for k in self.names if k == low or k.startswith(low + "\\")]:
            del self.names[k], self.data[k]


def text(name, value):
    return Value(name, 1, value.encode("utf-16-le") + b"\0\0")
