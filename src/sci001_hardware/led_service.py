"""
SCI001 LED Service

Controls SL Compact LEDs via CC on channel 16 using mido messages.

VERSION: v1.0.0
BASELINE: HARDWARE_FACTS_v1_0
"""

from typing import Iterable, List, Optional
import logging
import time

import mido

from .hardware_registry import LED_CHANNEL, VALID_LED_CC, LED_CC_MAP, ENCODER_TO_LED_CC

log = logging.getLogger(__name__)
log.addHandler(logging.NullHandler())


class LEDService:
    """
    LEDService sends CC messages on the validated LED channel (0-based index).
    LEDs are binary: 0 = off, 1 = on.

    Methods:
      - set_led(cc, on)
      - set_named_led(name, on)
      - flash(cc, duration)
      - all_on(cc_list)
      - all_off(cc_list)
      - chase(cc_list)
    """

    def __init__(self, outport) -> None:
        self._outport = outport

    def _send_cc(self, cc: int, value: int) -> None:
        if cc not in VALID_LED_CC and cc not in ENCODER_TO_LED_CC.values():
            log.warning("Attempt to send CC to non-validated LED CC: 0x%02X", cc)
        msg = mido.Message("control_change", channel=LED_CHANNEL, control=cc, value=value)
        try:
            self._outport.send(msg)
            log.debug("LED CC sent: control=0x%02X value=%d", cc, value)
        except Exception:
            log.exception("Failed to send LED CC 0x%02X", cc)
            raise

    def set_led(self, cc: int, on: bool) -> None:
        """Set a single LED by CC number."""
        val = 1 if on else 0
        self._send_cc(cc, val)

    def set_named_led(self, name: str, on: bool) -> None:
        """Set a named LED (B1..B8, REC)."""
        if name not in LED_CC_MAP:
            raise KeyError(f"Unknown LED name: {name}")
        self.set_led(LED_CC_MAP[name], on)

    def flash(self, cc: int, duration: float = 0.10) -> None:
        """Flash an LED: on -> wait -> off."""
        self.set_led(cc, True)
        time.sleep(duration)
        self.set_led(cc, False)

    def all_on(self, cc_list: Optional[Iterable[int]] = None) -> None:
        """Turn all LEDs on. Uses VALID_LED_CC by default."""
        cc_list = list(cc_list) if cc_list is not None else VALID_LED_CC
        for cc in cc_list:
            self.set_led(cc, True)

    def all_off(self, cc_list: Optional[Iterable[int]] = None) -> None:
        """Turn all LEDs off. Uses VALID_LED_CC by default."""
        cc_list = list(cc_list) if cc_list is not None else VALID_LED_CC
        for cc in cc_list:
            self.set_led(cc, False)

    def chase(self, cc_list: Optional[Iterable[int]] = None, delay: float = 0.08) -> None:
        """
        Simple chase animation across provided CCs (or validated LEDs).
        Lights each LED in sequence then turns it off.
        """
        cc_list = list(cc_list) if cc_list is not None else VALID_LED_CC
        for cc in cc_list:
            self.set_led(cc, True)
            time.sleep(delay)
            self.set_led(cc, False)
