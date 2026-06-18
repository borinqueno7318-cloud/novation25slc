"""
SCI001 Hardware API

Unified entrypoint for hardware access: ports, LCD, LEDs, SysEx startup/shutdown.
"""

from typing import Optional


class HardwareAPI:
    def __init__(
        self,
        input_port_name: Optional[str] = None,
        output_port_name: Optional[str] = None,
    ) -> None:
        ...

    @property
    def inport(self):
        ...

    @property
    def outport(self):
        ...

    @property
    def lcd(self):
        ...

    @property
    def led(self):
        ...

    def startup(self) -> None:
        ...

    def shutdown(self) -> None:
        ...
