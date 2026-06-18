"""
SCI001 Hardware Registry

Authoritative hardware constants and CC maps for Novation ReMOTE SL Compact.

This module is pure data. No side effects. Import safely.
"""

from typing import Dict, Iterable, List, Mapping, Range

# MIDI channel used for LED CC messages (0-based index)
LED_CHANNEL: int = 15  # MIDI Channel 16 (0-based)

# Authoritative LED ID map (hex values as ints)
LED_CC_MAP: Dict[str, int] = {
    "B1": 0x51,
    "B2": 0x53,
    "B3": 0x55,
    "B4": 0x54,
    "B5": 0x50,
    "B6": 0x52,
    "B7": 0x56,
    "B8": 0x57,
    "REC": 0x4C,
}

# Valid LED CC list (derived)
VALID_LED_CC: List[int] = list(LED_CC_MAP.values())

# Physical encoder index -> LED CC mapping (validated topology)
# Index 0..7 map to physical LED CCs (from validated prototype)
ENCODER_TO_LED_CC: Dict[int, int] = {
    0: 0x51,
    1: 0x53,
    2: 0x55,
    3: 0x54,
    4: 0x50,
    5: 0x52,
    6: 0x56,
    7: 0x57,
}

REC_LED_CC: int = LED_CC_MAP["REC"]

# Encoder banks (validated CC ranges)
ENCODER_BANKS: Mapping[str, range] = {
    "A": range(64, 72),   # 64-71 (0x40-0x47) Pan
    "B": range(92, 100),  # 92-99 (0x5C-0x63) Sends
    "C": range(16, 24),   # 16-23 (0x10-0x17) Volume
    "D": range(24, 32),   # 24-31 (0x18-0x1F) Macros
}

# Button banks (validated CC ranges)
BUTTON_BANKS: Mapping[str, range] = {
    "B1": range(32, 40),  # 32-39 (Mute)
    "B2": range(40, 48),  # 40-47 (Solo)
    "B3": range(48, 56),  # 48-55 (Arm)
    "B4": range(56, 64),  # 56-63 (Device)
}

# Bank selector CCs (encoders and buttons)
BANK_SELECT_ENCODER_CC: Dict[str, int] = {
    "A": 81,   # 0x51 (encoder bank A)
    "B": 83,   # 0x53
    "C": 85,   # 0x55
    "D": 106,  # 0x6A
}

BANK_SELECT_BUTTON_CC: Dict[str, int] = {
    "B1": 80,  # 0x50
    "B2": 82,  # 0x52
    "B3": 86,  # 0x56
    "B4": 87,  # 0x57
}

# Row select buttons
ROW_SELECT_CC: Dict[str, int] = {
    "ENC_F1": 90,  # 0x5A
    "BTN_F2": 91,  # 0x5B
}

# Transport CCs (validated)
TRANSPORT_CC_RANGE: range = range(72, 78)  # 72-77 (0x48-0x4D)

# Page up/down
PAGE_CC: Dict[str, int] = {
    "PAGE_UP": 88,   # 0x58
    "PAGE_DOWN": 89, # 0x59
}

# Pads toggle
PADS_TOGGLE_CC: int = 84  # 0x54

# Speed dial
SPEED_DIAL_CC: Dict[str, int] = {
    "TURN": 102,  # 0x66 (1=CW, 65=CCW)
    "PRESS": 101, # 0x65
}

# Drum pads (MIDI notes)
DRUM_PAD_NOTES: List[int] = list(range(36, 44))  # N36-43 (0x24-0x2B)

# LCD geometry and constraints (Novation Automap LCD)
LCD_ROWS: int = 2
LCD_COLS: int = 72
LCD_MAX_CHARS: int = LCD_ROWS * LCD_COLS  # 144
LCD_CHARSET_MAX: int = 0x7F  # ASCII upper bound

# Preferred port name patterns (ordered preference)
# These are used by port_resolver to match available ports.
PREFERRED_INPUT_PORT_NAMES: List[str] = [
    "Remote SL Compact",
    "MIDIIN2",
    "MIDIIN3",
    "MIDIIN",
]

PREFERRED_OUTPUT_PORT_NAMES: List[str] = [
    "MIDIOUT2",
    "MIDIOUT3",
    "Remote SL Compact",
    "MIDIOUT",
]

# Exported names
__all__ = [
    "LED_CHANNEL",
    "LED_CC_MAP",
    "VALID_LED_CC",
    "ENCODER_TO_LED_CC",
    "REC_LED_CC",
    "ENCODER_BANKS",
    "BUTTON_BANKS",
    "BANK_SELECT_ENCODER_CC",
    "BANK_SELECT_BUTTON_CC",
    "ROW_SELECT_CC",
    "TRANSPORT_CC_RANGE",
    "PAGE_CC",
    "PADS_TOGGLE_CC",
    "SPEED_DIAL_CC",
    "DRUM_PAD_NOTES",
    "LCD_ROWS",
    "LCD_COLS",
    "LCD_MAX_CHARS",
    "LCD_CHARSET_MAX",
    "PREFERRED_INPUT_PORT_NAMES",
    "PREFERRED_OUTPUT_PORT_NAMES",
]
