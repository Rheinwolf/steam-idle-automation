"""Steam Idle Automation for the Steam Deck: entry point that Decky Loader starts."""
import asyncio
import os
import sys

import decky

# Decky adds py_modules to the path itself; this also covers other ways of loading the file.
sys.path.append(os.path.join(os.path.dirname(os.path.realpath(__file__)), "py_modules"))

from sia_deck.service import Service  # noqa: E402


class Plugin:
    def __init__(self):
        self.service = None
        self.task = None

    async def _main(self):
        self._service()
        self.task = asyncio.get_running_loop().create_task(self.service.run())

    def _service(self):
        # The panel may ask before _main has run.
        if self.service is None:
            self.service = Service(decky.DECKY_PLUGIN_SETTINGS_DIR, decky.emit, decky.logger,
                                   getattr(decky, "DECKY_PLUGIN_VERSION", ""))
            self.service.load()
        return self.service

    async def _unload(self):
        if self.task is not None:
            self.task.cancel()
            await asyncio.gather(self.task, return_exceptions=True)     # ended before Decky closes the loop

    # -- called by the panel (src/backend.ts) -----------------------------------------
    async def get_state(self):
        return await self._service().answer(self._service().state())

    async def set_prefs(self, changes):
        return await self._service().answer(self._service().set_prefs(changes))

    async def reset_prefs(self):
        return await self._service().answer(self._service().reset_prefs())

    async def search(self, port):
        return await self._service().answer(self._service().search(port))

    async def look(self, address):
        return await self._service().answer(self._service().look(address))

    async def pair(self, host, port, tls, fingerprint, code):
        return await self._service().answer(self._service().pair(host, port, tls, fingerprint, code))

    async def remove(self, pc_id):
        return await self._service().answer(self._service().remove(pc_id))

    async def select(self, pc_id):
        return await self._service().answer(self._service().select(pc_id))

    async def status(self, pc_id):
        return await self._service().answer(self._service().status(pc_id))

    async def games(self, pc_id, name, flt, query, offset, limit):
        return await self._service().answer(self._service().games(pc_id, name, flt, query, offset, limit))

    async def action(self, pc_id, name, extra=None):
        return await self._service().answer(self._service().action(pc_id, name, extra))
