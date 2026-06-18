"""
SCI001 LCD Service

High-level LCD interface using SysEx commands from sysex_service.

VERSION: v1.0.0
BASELINE: HARDWARE_FACTS_v1_0 and sysex_service v1.0.0
"""

from typing import Optional
import logging

from . import sysex_service
from .hardware_registry import LCD_COLS, LCD_ROWS, LCD_MAX_CHARS, LCD_CHARSET_MAX

log = logging.getLogger(__name__)
log.addHandler(logging.NullHandler())


class LCDService:
    """
    Provide simple, validated LCD operations for the Novation SL Compact.

    - clear_display(): clears both rows
    - write_line(row_index, text, column=0): write a single row (0 or 1)
    - show_two_lines(line1, line2): clear+write both rows
    """

    def __init__(self, outport) -> None:
        self._outport = outport

    def _validate_row_index(self, row_index: int) -> None:
        if row_index not in (0, 1):
            raise ValueError("row_index must be 0 or 1")

    def _sanitize_and_truncate(self, text: Optional[str], max_len: int) -> str:
        if text is None:
            return ""
        # Replace non-ASCII (>0x7F) with '?'
        sanitized = "".join((ch if ord(ch) <= LCD_CHARSET_MAX else "?") for ch in text)
        return sanitized[:max_len]

    def clear_display(self) -> None:
        """
        Clear the entire display by sending an empty two-line write (prototype uses clear+write).
        """
        try:
            payload = sysex_service.build_lcd_write("", "")
            sysex_service.send_sysex(self._outport, payload, label="LCD_CLEAR")
            log.info("LCD cleared")
        except Exception:
            log.exception("Failed to clear LCD")
            raise

    def write_line(self, row_index: int, text: str, column: int = 0) -> None:
        """
        Write a single row. This implementation builds a two-line payload with the
        requested row updated and the other row left blank to avoid partial-state issues.
        """
        self._validate_row_index(row_index)
        if column < 0 or column >= LCD_COLS:
            raise ValueError("column out of range")

        # Prepare rows
        if row_index == 0:
            r1 = self._sanitize_and_truncate(text, LCD_COLS - column)
            r2 = ""
        else:
            r1 = ""
            r2 = self._sanitize_and_truncate(text, LCD_COLS - column)

        try:
            payload = sysex_service.build_lcd_write(r1, r2)
            sysex_service.send_sysex(self._outport, payload, label=f"LCD_WRITE_ROW{row_index}")
            log.info("LCD wrote row %d", row_index)
        except Exception:
            log.exception("Failed to write LCD row %d", row_index)
            raise

    def show_two_lines(self, line1: Optional[str], line2: Optional[str]) -> None:
        """
        Clear and write both lines. Truncates to 72 chars per row and sanitizes non-ASCII.
        """
        r1 = self._sanitize_and_truncate(line1 or "", LCD_COLS)
        r2 = self._sanitize_and_truncate(line2 or "", LCD_COLS)
        try:
            payload = sysex_service.build_lcd_write(r1, r2)
            sysex_service.send_sysex(self._outport, payload, label="LCD_WRITE_2LINES")
            log.info("LCD wrote two lines")
        except Exception:
            log.exception("Failed to write two-line LCD")
            raise
