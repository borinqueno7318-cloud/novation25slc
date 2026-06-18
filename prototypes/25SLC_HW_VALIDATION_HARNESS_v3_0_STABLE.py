# ============================================================
# FILE:
# 25SLC_HW_VALIDATION_HARNESS_v3_0_STABLE.py
#
# BASELINE:
# BANK_OFFSET_ENGINE_v1_13_1_STARTUP_BANK_SYNC
#
# PURPOSE:
# Deterministic hardware validation harness
# for Novation ReMOTE SL Compact.
#
# DESIGN POLICY:
# ------------------------------------------------------------
# - Preserve validated transport behavior
# - Preserve validated startup sequence
# - Preserve validated LED CC transmission
# - Preserve validated bank sync parser
# - NO speculative renderer abstraction
# - NO semantic LED namespace
# - NO synthetic MIDI event injection
# - NO randomized stress generation
#
# VALIDATED HARDWARE FACTS:
# ------------------------------------------------------------
# ONLY controllable LEDs:
#
# 0x50
# 0x51
# 0x52
# 0x53
# 0x54
# 0x55
# 0x56
# 0x57
# 0x4C (REC)
#
# MIDI CHANNEL:
# channel=15 (MIDI CH16)
#
# ============================================================

import mido
import time
import logging
import traceback
from collections import Counter

# ============================================================
# VERSION
# ============================================================

VERSION = "v3_0_STABLE"

# ============================================================
# LOGGING
# ============================================================

LOG_FILE = "25SLC_HW_VALIDATION_v3_0.log"
RESULT_FILE = "25SLC_HW_VALIDATION_RESULTS_v3_0.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE, mode="w"),
        logging.StreamHandler()
    ]
)

log = logging.getLogger(__name__)

# ============================================================
# HARDWARE CONSTANTS
# ============================================================

LED_CHANNEL = 15

VALID_LED_CC = [
    0x50,
    0x51,
    0x52,
    0x53,
    0x54,
    0x55,
    0x56,
    0x57,
    0x4C
]

LED_NAMES = {
    0x50: "B1",
    0x51: "B2",
    0x52: "B3",
    0x53: "B4",
    0x54: "B5",
    0x55: "B6",
    0x56: "B7",
    0x57: "B8",
    0x4C: "REC"
}

BANK_CC = {
    81: "A",
    83: "B",
    85: "C",
    106: "D"
}

ENCODER_MAP = {
    "A": range(64, 72),
    "B": range(92, 100),
    "C": range(16, 24),
    "D": range(24, 32)
}

# ============================================================
# GLOBAL DIAGNOSTICS
# ============================================================

CURRENT_BANK = None

CC_COUNTER = Counter()
EVENT_COUNTER = Counter()

# ============================================================
# VALIDATION MANAGER
# ============================================================

class ValidationManager:

    @staticmethod
    def validated_choice(prompt, valid):

        choice = input(prompt).strip()

        while choice not in valid:

            print(f"Invalid selection. Valid: {valid}")

            choice = input(prompt).strip()

        return choice

    @staticmethod
    def log_result(test_name, status, notes=""):

        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")

        line = (
            f"{timestamp} | "
            f"{test_name} | "
            f"{status} | "
            f"{notes}\n"
        )

        with open(RESULT_FILE, "a", encoding="utf-8") as f:
            f.write(line)

        log.info(f"[RESULT] {line.strip()}")

    @staticmethod
    def prompt_result(test_name):

        print("")
        print(f"=== VERIFY: {test_name} ===")
        print("1 = PASS")
        print("2 = FAIL")
        print("3 = ERROR")

        choice = ValidationManager.validated_choice(
            "Result: ",
            ("1", "2", "3")
        )

        if choice == "1":

            ValidationManager.log_result(
                test_name,
                "PASS"
            )

        elif choice == "2":

            notes = input("Failure notes: ")

            ValidationManager.log_result(
                test_name,
                "FAIL",
                notes
            )

        else:

            notes = input("Error notes: ")

            ValidationManager.log_result(
                test_name,
                "ERROR",
                notes
            )

# ============================================================
# PORT MANAGEMENT
# ============================================================

class PortManager:

    @staticmethod
    def resolve_input_port():

        names = mido.get_input_names()

        log.info("[PORT SCAN] INPUTS")

        for idx, name in enumerate(names):

            log.info(f"IN  {idx}: {name}")

        for name in names:

            if "MIDIIN3" in name:
                return name

        raise RuntimeError("MIDIIN3 input not found")

    @staticmethod
    def resolve_output_port():

        names = mido.get_output_names()

        log.info("[PORT SCAN] OUTPUTS")

        for idx, name in enumerate(names):

            log.info(f"OUT {idx}: {name}")

        for name in names:

            if "MIDIOUT3" in name:
                return name

        raise RuntimeError("MIDIOUT3 output not found")

# ============================================================
# TRANSPORT LAYER
# ============================================================

class HardwareTransport:

    def __init__(self, outport):

        self.outport = outport

    def send_cc(self, cc, value):

        if cc not in VALID_LED_CC:

            log.warning(f"[INVALID LED CC] {cc}")
            return

        value = 1 if value else 0

        try:

            self.outport.send(
                mido.Message(
                    "control_change",
                    channel=LED_CHANNEL,
                    control=cc,
                    value=value
                )
            )

            log.info(
                f"[CC SEND] "
                f"CC={hex(cc)} "
                f"VALUE={value}"
            )

        except Exception as e:

            log.error(f"[CC ERROR] {e}")

    def send_sysex(self, data, label="SYSEX"):

        try:

            self.outport.send(
                mido.Message(
                    "sysex",
                    data=data[1:-1]
                )
            )

            log.info(f"[SYSEX SEND] {label}")

        except Exception as e:

            log.error(
                f"[SYSEX ERROR] "
                f"{label}: {e}"
            )

# ============================================================
# SYSEX ENGINE
# ============================================================

class SysExEngine:

    @staticmethod
    def sysex_online():

        return [
            0xF0,0x00,0x20,0x29,0x03,0x03,
            0x12,0x00,0x02,0x00,
            0x01,0x01,
            0xF7
        ]

    @staticmethod
    def sysex_offline():

        return [
            0xF0,0x00,0x20,0x29,0x03,0x03,
            0x12,0x00,0x02,0x00,
            0x01,0x00,
            0xF7
        ]

    @staticmethod
    def sysex_t37():

        return [
            0xF0,0x00,0x20,0x29,0x03,0x03,
            0x10,0x04,0x02,0x00,
            0x01,0x01,
            0xF7
        ]

    @staticmethod
    def sysex_t38():

        return [
            0xF0,0x00,0x20,0x29,0x03,0x03,
            0x10,0x05,0x02,0x00,
            0x01,0x01,
            0xF7
        ]

    @staticmethod
    def sanitize_text(text):

        sanitized = []

        for c in text:

            val = ord(c)

            if val > 0x7F:
                val = ord("?")

            sanitized.append(val)

        return sanitized

    @staticmethod
    def build_lcd_sysex(line1, line2):

        line1 = line1[:72]
        line2 = line2[:72]

        r1 = SysExEngine.sanitize_text(line1) + [0x00]
        r2 = SysExEngine.sanitize_text(line2) + [0x00]

        return [
            0xF0,0x00,0x20,0x29,0x03,0x03,

            0x12,0x00,0x02,0x00,

            0x02,0x02,0x04,

            0x01,0x00,0x01,
            0x04,*r1,

            0x01,0x00,0x03,
            0x04,*r2,

            0xF7
        ]

# ============================================================
# LED CONTROLLER
# ============================================================

class LEDController:

    def __init__(self, transport):

        self.tx = transport

    def led_on(self, cc):

        self.tx.send_cc(cc, 1)

    def led_off(self, cc):

        self.tx.send_cc(cc, 0)

    def all_on(self):

        for cc in VALID_LED_CC:

            self.led_on(cc)

            time.sleep(0.08)

    def all_off(self):

        for cc in VALID_LED_CC:

            self.led_off(cc)

            time.sleep(0.08)

    def chase(self):

        for cc in VALID_LED_CC:

            self.led_on(cc)

            time.sleep(0.08)

            self.led_off(cc)

    def flash(self, cc, duration=0.10):

        self.led_on(cc)

        time.sleep(duration)

        self.led_off(cc)

# ============================================================
# LCD CONTROLLER
# ============================================================

class LCDController:

    def __init__(self, transport):

        self.tx = transport

    def show(self, line1, line2):

        data = SysExEngine.build_lcd_sysex(
            line1,
            line2
        )

        self.tx.send_sysex(
            data,
            "LCD"
        )

# ============================================================
# INPUT MONITOR
# ============================================================

class InputMonitor:

    @staticmethod
    def detect_bank_from_cc(cc):

        for bank, rng in ENCODER_MAP.items():

            if cc in rng:
                return bank

        return None

    @staticmethod
    def parse_event(msg):

        global CURRENT_BANK

        if msg.type != "control_change":
            return None

        CC_COUNTER[msg.control] += 1

        # ----------------------------------------------------
        # BANK BUTTON
        # ----------------------------------------------------

        if msg.control in BANK_CC:

            if msg.value == 1:

                CURRENT_BANK = BANK_CC[msg.control]

                EVENT_COUNTER["bank"] += 1

                return {
                    "type": "bank",
                    "bank": CURRENT_BANK
                }

        # ----------------------------------------------------
        # ENCODER EVENT
        # ----------------------------------------------------

        if msg.value in (63, 65):

            detected_bank = (
                InputMonitor.detect_bank_from_cc(
                    msg.control
                )
            )

            if detected_bank is None:
                return None

            if CURRENT_BANK is None:

                CURRENT_BANK = detected_bank

                log.info(
                    f"[BANK SYNC] "
                    f"{CURRENT_BANK}"
                )

            elif CURRENT_BANK != detected_bank:

                log.warning(
                    f"[BANK RESYNC] "
                    f"{CURRENT_BANK} -> "
                    f"{detected_bank}"
                )

                CURRENT_BANK = detected_bank

            rng = ENCODER_MAP[CURRENT_BANK]

            index = msg.control - rng.start

            delta = 1 if msg.value == 65 else -1

            EVENT_COUNTER["encoder"] += 1

            return {
                "type": "encoder",
                "bank": CURRENT_BANK,
                "index": index,
                "delta": delta
            }

        return None

# ============================================================
# TEST HARNESS
# ============================================================

class HardwareValidationHarness:

    def __init__(self, inport, outport):

        self.inport = inport
        self.outport = outport

        self.tx = HardwareTransport(outport)

        self.led = LEDController(self.tx)

        self.lcd = LCDController(self.tx)

    def startup_sequence(self):

        log.info("[INIT] START")

        self.tx.send_sysex(
            SysExEngine.sysex_online(),
            "ONLINE"
        )

        time.sleep(0.15)

        self.tx.send_sysex(
            SysExEngine.sysex_t37(),
            "T37"
        )

        time.sleep(0.10)

        self.tx.send_sysex(
            SysExEngine.sysex_t38(),
            "T38"
        )

        time.sleep(0.10)

        self.lcd.show(
            "25SLC HW VALID",
            "READY"
        )

        log.info("[INIT] COMPLETE")

    def shutdown_sequence(self):

        self.tx.send_sysex(
            SysExEngine.sysex_offline(),
            "OFFLINE"
        )

    def test_led_all_on(self):

        self.led.all_on()

        ValidationManager.prompt_result(
            "LED_ALL_ON"
        )

    def test_led_all_off(self):

        self.led.all_off()

        ValidationManager.prompt_result(
            "LED_ALL_OFF"
        )

    def test_led_chase(self):

        self.led.chase()

        ValidationManager.prompt_result(
            "LED_CHASE"
        )

    def test_lcd(self):

        line1 = input("LCD LINE1: ")
        line2 = input("LCD LINE2: ")

        self.lcd.show(line1, line2)

        ValidationManager.prompt_result(
            "LCD_TEST"
        )

    def test_encoder_monitor(self):

        print("")
        print("Rotate encoders. CTRL+C to stop.")

        try:

            while True:

                for msg in self.inport.iter_pending():

                    evt = InputMonitor.parse_event(msg)

                    if evt:

                        log.info(f"[EVENT] {evt}")

                        if evt["type"] == "encoder":

                            idx = (
                                evt["index"] %
                                len(VALID_LED_CC)
                            )

                            cc = VALID_LED_CC[idx]

                            self.led.flash(cc)

                            self.lcd.show(
                                f"BANK {evt['bank']}",
                                f"ENC {evt['index']} "
                                f"D{evt['delta']:+d}"
                            )

                time.sleep(0.002)

        except KeyboardInterrupt:

            print("")

            ValidationManager.prompt_result(
                "ENCODER_MONITOR"
            )

    def menu(self):

        while True:

            print("")
            print(f"=== 25SLC HW VALIDATION {VERSION} ===")
            print("1) LED ALL ON")
            print("2) LED ALL OFF")
            print("3) LED CHASE")
            print("4) LCD TEST")
            print("5) ENCODER MONITOR")
            print("0) EXIT")

            choice = input("Select: ").strip()

            if choice == "0":
                return

            elif choice == "1":
                self.test_led_all_on()

            elif choice == "2":
                self.test_led_all_off()

            elif choice == "3":
                self.test_led_chase()

            elif choice == "4":
                self.test_lcd()

            elif choice == "5":
                self.test_encoder_monitor()

            else:
                print("Invalid selection")

# ============================================================
# MAIN
# ============================================================

def main():

    log.info(f"[BOOT] {VERSION}")

    input_name = PortManager.resolve_input_port()

    output_name = PortManager.resolve_output_port()

    with (
        mido.open_input(input_name) as inport,
        mido.open_output(output_name) as outport
    ):

        harness = HardwareValidationHarness(
            inport,
            outport
        )

        try:

            harness.startup_sequence()

            harness.menu()

        finally:

            harness.shutdown_sequence()

# ============================================================
# ENTRY
# ============================================================

if __name__ == "__main__":

    try:

        main()

    except Exception as e:

        log.error(f"[FATAL] {e}")

        traceback.print_exc()

        input("Press Enter to exit...")