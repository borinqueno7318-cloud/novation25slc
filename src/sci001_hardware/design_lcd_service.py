"""
SCI001 LCD Service

High-level LCD interface using SysEx commands.
"""

from typing import Optional


class LCDService:
    def __init__(self, outport) -> None:
        ...

    def clear_display(self) -> None:
        ...

    def write_line(
        self,
        row_index: int,
        text: str,
        column: int = 0,
    ) -> None:
        ...

    def show_two_lines(
        self,
        line1: Optional[str],
        line2: Optional[str],
    ) -> None:
        ...
