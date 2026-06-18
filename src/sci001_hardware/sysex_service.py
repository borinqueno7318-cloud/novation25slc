"""
SCI001 SysEx Service

Builds validated SysEx messages for Novation Automap LCD and provides a
send_sysex wrapper that sends the exact byte sequences expected by the device.

VERSION: v1.0.0
BASELINE: 25SLC_HW_VALIDATION_HARNESS_v3_0_STABLE.py and RUNTIME_CORE_v1_0_1_LED_SEQUENCE_FIX.py
"""

from typing import Iterable, List, Sequence
import logging

import mido

log = logging.getLogger(__name__)
log.addHandler(logging.NullHandler())

# Common Automap SysEx header (first 10 bytes before command)
_AUTOMAP_HEADER = [0xF0, 0x00, 0x20, 0x29, 0x03, 0x03, 0x12, 0x00, 0x02, 0x00]


def _frame_sysex(payload: Iterable[int]) -> List[int]:
    """
    Ensure payload is a full SysEx message (starts with F0 and ends with F7).
    If payload already includes F0/F7, return a copy; otherwise frame it.
    """
    data = list(payload)
    if not data:
        return [0xF0, 0xF7]
    if data[0] != 0xF0:
        data = [0xF0] + data
    if data[-1] != 0xF7:
        data = data + [0xF7]
    return data


def sysex_online() -> List[int]:
    """Return the exact SysEx message to put device online."""
    return [0xF0, 0x00, 0x20, 0x29, 0x03, 0x03, 0x12, 0x00, 0x02, 0x00, 0x01, 0x01, 0xF7]


def sysex_offline() -> List[int]:
    """Return the exact SysEx message to take device offline."""
    return [0xF0, 0x00, 0x20, 0x29, 0x03, 0x03, 0x12, 0x00, 0x02, 0x00, 0x01, 0x00, 0xF7]


def sysex_t37() -> List[int]:
    """Return the T37 SysEx message used in validated startup."""
    return [0xF0, 0x00, 0x20, 0x29, 0x03, 0x03, 0x10, 0x04, 0x02, 0x00, 0x01, 0x01, 0xF7]


def sysex_t38() -> List[int]:
    """Return the T38 SysEx message used in validated startup."""
    return [0xF0, 0x00, 0x20, 0x29, 0x03, 0x03, 0x10, 0x05, 0x02, 0x00, 0x01, 0x01, 0xF7]


def _sanitize_text(text: str) -> List[int]:
    """
    Convert text to ASCII bytes, replacing characters > 0x7F with '?' (0x3F).
    Returns a list of integer byte values.
    """
    result: List[int] = []
    for ch in text:
        code = ord(ch)
        if code > 0x7F:
            code = ord("?")
        result.append(code)
    return result


def build_lcd_text_payload(text: str) -> List[int]:
    """
    Build a text payload for the LCD subcommand (04 <ASCII...> 00).
    The caller must ensure text length constraints (72 chars per row).
    """
    ascii_bytes = _sanitize_text(text)
    return [0x04] + ascii_bytes + [0x00]


def build_lcd_cursor(column: int, row_code: int) -> List[int]:
    """
    Build the cursor subcommand: 01 <column> <row_code>
    row_code: 1=LH top, 2=RH top, 3=LH bottom, 4=RH bottom
    """
    return [0x01, column & 0xFF, row_code & 0xFF]


def build_lcd_clear_subcommand() -> List[int]:
    """
    Build the clear subcommand header used in the validated clear example.
    The validated prototype used: 02 02 04 (clear + text block)
    We return the sequence that precedes text blocks in the validated examples.
    """
    return [0x02, 0x02, 0x04]


def build_lcd_write(row1: str, row2: str) -> List[int]:
    """
    Build a full SysEx message that clears and writes two rows.
    This follows the validated example:
      HEADER + 02 02 04
      01 <col> <row> 04 <ASCII...> 00
      01 <col> <row> 04 <ASCII...> 00
      F7

    Truncates each row to 72 chars. Uses column 0 and row codes 1 (top-left) and 3 (bottom-left).
    """
    r1 = (row1 or "")[:72]
    r2 = (row2 or "")[:72]

    payload: List[int] = []
    # Header (without leading F0; _frame_sysex will add F0/F7 if needed)
    payload.extend(_AUTOMAP_HEADER[1:])  # we will frame later; keep consistent with prototypes
    # Insert CMD = 02 (LCD)
    # The validated header already includes CMD position; to be explicit, build full message:
    # Use the full header as in prototypes
    payload = _AUTOMAP_HEADER[:]  # start with full header
    # Add the clear/text block marker used in examples
    payload.extend([0x02, 0x02, 0x04])
    # Top row: cursor + text
    payload.extend(build_lcd_cursor(0, 1))
    payload.extend(build_lcd_text_payload(r1))
    # Bottom row: cursor + text
    payload.extend(build_lcd_cursor(0, 3))
    payload.extend(build_lcd_text_payload(r2))
    # Ensure framing
    return _frame_sysex(payload)


def send_sysex(outport, data: Sequence[int], label: str = "SYSEX") -> None:
    """
    Send a SysEx message via the provided mido output port.

    Args:
        outport: mido output port object (must support .send(mido.Message(...))).
        data: Iterable of integer bytes representing a full SysEx message or payload.
        label: Optional label for logging.

    Behavior:
        - If data includes F0/F7 framing, it is used as-is.
        - If not, framing is added.
    """
    try:
        framed = _frame_sysex(data)
        # mido expects the data payload without F0/F7 when using mido.Message('sysex', data=...)
        # The prototypes used data[1:-1] when sending via mido.
        payload = framed[1:-1]
        msg = mido.Message("sysex", data=payload)
        outport.send(msg)
        log.info("[SYSEX SEND] %s (%d bytes)", label, len(payload))
    except Exception as exc:  # pragma: no cover - environment dependent
        log.exception("[SYSEX ERROR] %s: %s", label, exc)
        raise
