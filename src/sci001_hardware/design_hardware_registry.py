"""
SCI001 Hardware Registry

Authoritative hardware constants and CC maps for Novation ReMOTE SL Compact.
"""

LED_CHANNEL: int

LED_CC_MAP: dict[str, int]
VALID_LED_CC: list[int]
REC_LED_CC: int

ENCODER_BANKS: dict[str, range]
BUTTON_BANKS: dict[str, range]

BANK_SELECT_ENCODER_CC: dict[str, int]
BANK_SELECT_BUTTON_CC: dict[str, int]

ROW_SELECT_CC: dict[str, int]

TRANSPORT_CC_RANGE: range
PAGE_CC: dict[str, int]

SPEED_DIAL_CC: dict[str, int]

DRUM_PAD_NOTES: list[int]
