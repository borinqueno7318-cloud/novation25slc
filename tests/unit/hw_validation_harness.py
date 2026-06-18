"""
SCI008 Hardware Validation Harness

Wraps SCI001 HardwareAPI to run physical hardware tests.
"""

from sci001_hardware.hardware_api import HardwareAPI


class HardwareValidationHarness:
    def __init__(self, api: HardwareAPI) -> None:
        ...

    def run_startup_sequence_test(self) -> None:
        ...

    def run_led_all_on_test(self) -> None:
        ...

    def run_led_all_off_test(self) -> None:
        ...

    def run_led_chase_test(self) -> None:
        ...

    def run_lcd_two_line_test(
        self,
        line1: str,
        line2: str,
    ) -> None:
        ...

    def run_encoder_monitor_test(self) -> None:
        ...
