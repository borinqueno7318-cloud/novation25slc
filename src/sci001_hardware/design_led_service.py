"""
SCI001 LED Service

Controls SL Compact LEDs via CC on channel 16.
"""

from typing import Iterable


class LEDService:
    def __init__(self, outport) -> None:
        ...

    def set_led(self, cc: int, on: bool) -> None:
        ...

    def set_named_led(self, name: str, on: bool) -> None:
        ...

    def flash(self, cc: int, duration: float = 0.10) -> None:
        ...

    def all_on(self, cc_list: Iterable[int] | None = None) -> None:
        ...

    def all_off(self, cc_list: Iterable[int] | None = None) -> None:
        ...

    def chase(self, cc_list: Iterable[int] | None = None) -> None:
        ...
