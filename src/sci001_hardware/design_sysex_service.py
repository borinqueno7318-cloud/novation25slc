"""
SCI001 SysEx Service

Builds and sends SysEx messages for ONLINE/OFFLINE and LCD operations.
"""

from typing import Sequence


def sysex_online() -> list[int]:
    ...


def sysex_offline() -> list[int]:
    ...


def sysex_t37() -> list[int]:
    ...


def sysex_t38() -> list[int]:
    ...


def build_lcd_clear_display() -> list[int]:
    ...


def build_lcd_cursor(column: int, row_code: int) -> list[int]:
    ...


def build_lcd_text(text: str) -> list[int]:
    ...


def build_lcd_write(
    row_index: int,
    text: str,
    column: int = 0,
) -> list[int]:
    ...


def send_sysex(
    outport,
    data: Sequence[int],
    label: str = "SYSEX",
) -> None:
    ...
