# ============================================================
# FILE:
# RUNTIME_CORE_v1_0_1_LED_SEQUENCE_FIX.py
#
# BASELINE:
# RUNTIME_CORE_v1_0_VALIDATED_SINGLE_FILE_TEST.py
#
# CHANGE TYPE:
# MINIMAL INCREMENTAL PATCH
#
# PURPOSE:
# Fix validated physical LED ordering mismatch.
#
# DESIGN RULES:
# ------------------------------------------------------------
# - Preserve validated startup behavior
# - Preserve validated SysEx ordering
# - Preserve validated transport behavior
# - Preserve validated encoder parsing
# - Preserve validated runtime loop
# - Preserve validated bank auto-sync
# - NO architectural rewrites
# - NO renderer abstraction
# - NO synthetic event injection
# - NO speculative runtime layers
#
# ONLY CHANGE:
# ------------------------------------------------------------
# Encoder index → physical LED CC mapping
#
# VALIDATED PHYSICAL LED TOPOLOGY:
#
# INDEX : PHYSICAL LED CC
#
# 0 -> 0x51
# 1 -> 0x53
# 2 -> 0x55
# 3 -> 0x54
# 4 -> 0x50
# 5 -> 0x52
# 6 -> 0x56
# 7 -> 0x57
#
# ============================================================

import logging
import mido
import time
import traceback
from collections import Counter

# ============================================================
# VERSION
# ============================================================

VERSION = "v1_0_1_LED_SEQUENCE_FIX"

# ============================================================
# LOGGING
# ============================================================

LOG_FILE = "runtime_core_v1_0_1.log"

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
# CONSTANTS
# ============================================================

LED_CHANNEL = 15

# ------------------------------------------------------------
# VALIDATED PHYSICAL LED ORDER
# ------------------------------------------------------------

ENCODER_TO_LED_CC = {
    0: 0x51,
    1: 0x53,
    2: 0x55,
    3: 0x54,
    4: 0x50,
    5: 0x52,
    6: 0x56,
    7: 0x57,
}

REC_LED_CC = 0x4C

VALID_LED_CC = list(ENCODER_TO_LED_CC.values()) + [
    REC_LED_CC
]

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
# DIAGNOSTICS
# ============================================================

CC_COUNTER = Counter()
EVENT_COUNTER = Counter()

CURRENT_BANK = None

# ============================================================
# LOGGER WRAPPER
# ============================================================

class Logger:

    @staticmethod
    def info(message):
        log.info(message)

    @staticmethod
    def warning(message):
        log.warning(message)

    @staticmethod
    def error(message):
        log.error(message)

# ============================================================
# PORT RESOLUTION
# ============================================================

class PortResolver:

    @staticmethod
    def resolve_input_port():

        names = mido.get_input_names()

        Logger.info("[PORT SCAN] INPUTS")

        for idx, name in enumerate(names):

            Logger.info(f"IN  {idx}: {name}")

        for name in names:

            if "MIDIIN3" in name:

                Logger.info(f"[RESOLVE INPUT] {name}")

                return name

        raise RuntimeError("MIDIIN3 input not found")

    @staticmethod
    def resolve_output_port():

        names = mido.get_output_names()

        Logger.info("[PORT SCAN] OUTPUTS")

        for idx, name in enumerate(names):

            Logger.info(f"OUT {idx}: {name}")

        for name in names:

            if "MIDIOUT3" in name:

                Logger.info(f"[RESOLVE OUTPUT] {name}")

                return name

        raise RuntimeError("MIDIOUT3 output not found")

# ============================================================
# SYSEX ENGINE
# ============================================================

class SysExEngine:

    @staticmethod
    def send_sysex(outport, data, label="SYSEX"):

        try:

            outport.send(
                mido.Message(
                    "sysex",
                    data=data[1:-1]
                )
            )

            Logger.info(f"[SYSEX SEND] {label}")

        except Exception as ex:

            Logger.error(f"[SYSEX ERROR] {ex}")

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
    def encode_row(text):

        text = (text or "")[:72].ljust(72)

        return [ord(c) for c in text] + [0x00]

    @staticmethod
    def sysex_lcd(row1, row2):

        r1 = SysExEngine.encode_row(row1)
        r2 = SysExEngine.encode_row(row2)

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
# TRANSMISSION LAYER
# ============================================================

class TransmissionLayer:

    def __init__(self, outport):

        self.outport = outport

    def send_cc(self, cc, value):

        if cc not in VALID_LED_CC:

            Logger.warning(
                f"[INVALID LED CC] {hex(cc)}"
            )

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

            Logger.info(
                f"[CC SEND] "
                f"CC={hex(cc)} "
                f"VALUE={value}"
            )

        except Exception as ex:

            Logger.error(f"[CC ERROR] {ex}")

# ============================================================
# LCD ENGINE
# ============================================================

class LCDEngine:

    def __init__(self, outport):

        self.outport = outport

    def show(self, line1, line2):

        SysExEngine.send_sysex(
            self.outport,
            SysExEngine.sysex_lcd(line1, line2),
            "LCD"
        )

# ============================================================
# LED ENGINE
# ============================================================

class LEDEngine:

    def __init__(self, tx_layer):

        self.tx = tx_layer

    def led_on(self, cc):

        self.tx.send_cc(cc, 1)

    def led_off(self, cc):

        self.tx.send_cc(cc, 0)

    def flash(self, cc, duration=0.10):

        self.led_on(cc)

        time.sleep(duration)

        self.led_off(cc)

# ============================================================
# ROUTER
# ============================================================

class EventRouter:

    @staticmethod
    def detect_bank_from_encoder_cc(cc):

        for bank, rng in ENCODER_MAP.items():

            if cc in rng:
                return bank

        return None

    @staticmethod
    def parse(msg):

        global CURRENT_BANK

        if msg.type != "control_change":
            return None

        CC_COUNTER[msg.control] += 1

        # ----------------------------------------------------
        # BANK BUTTONS
        # ----------------------------------------------------

        if msg.control in BANK_CC:

            if msg.value == 1:

                CURRENT_BANK = BANK_CC[msg.control]

                EVENT_COUNTER["bank"] += 1

                Logger.info(
                    f"[BANK SYNC] {CURRENT_BANK}"
                )

                return {
                    "type": "bank",
                    "bank": CURRENT_BANK
                }

        # ----------------------------------------------------
        # ENCODERS
        # ----------------------------------------------------

        if msg.value in (63, 65):

            detected_bank = (
                EventRouter.detect_bank_from_encoder_cc(
                    msg.control
                )
            )

            if detected_bank is None:
                return None

            if CURRENT_BANK is None:

                CURRENT_BANK = detected_bank

                Logger.info(
                    f"[BANK AUTO-SYNC] "
                    f"{CURRENT_BANK}"
                )

            else:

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
# RUNTIME
# ============================================================

class Runtime:

    def __init__(self, inport, outport):

        self.inport = inport
        self.outport = outport

        self.tx = TransmissionLayer(outport)

        self.led = LEDEngine(self.tx)

        self.lcd = LCDEngine(outport)

        self.running = True

    def startup(self):

        Logger.info("[INIT] START")

        SysExEngine.send_sysex(
            self.outport,
            SysExEngine.sysex_online(),
            "ONLINE"
        )

        time.sleep(0.15)

        SysExEngine.send_sysex(
            self.outport,
            SysExEngine.sysex_t37(),
            "T37"
        )

        time.sleep(0.10)

        SysExEngine.send_sysex(
            self.outport,
            SysExEngine.sysex_t38(),
            "T38"
        )

        time.sleep(0.10)

        self.lcd.show(
            "25SLC Runtime Core",
            "READY"
        )

        Logger.info("[INIT] COMPLETE")

    def shutdown(self):

        Logger.info("[SHUTDOWN]")

        SysExEngine.send_sysex(
            self.outport,
            SysExEngine.sysex_offline(),
            "OFFLINE"
        )

    def handle_event(self, evt):

        Logger.info(f"[EVENT] {evt}")

        if evt["type"] != "encoder":
            return

        index = evt["index"]

        if index not in ENCODER_TO_LED_CC:

            Logger.warning(
                f"[INVALID INDEX] {index}"
            )

            return

        # ----------------------------------------------------
        # VALIDATED PHYSICAL LED MAPPING
        # ----------------------------------------------------

        led_cc = ENCODER_TO_LED_CC[index]

        self.led.flash(led_cc)

        self.lcd.show(
            f"BANK {evt['bank']} ENC {index}",
            f"LED {hex(led_cc)} "
            f"D{evt['delta']:+d}"
        )

    def loop(self):

        self.startup()

        Logger.info("[RUNTIME] ACTIVE")
        Logger.info(
            "[INSTRUCTION] Rotate encoders "
            "or press CTRL+C to exit."
        )

        try:

            while self.running:

                for msg in self.inport.iter_pending():

                    evt = EventRouter.parse(msg)

                    if evt is not None:

                        self.handle_event(evt)

                time.sleep(0.002)

        except KeyboardInterrupt:

            Logger.info("[EXIT REQUEST]")

        finally:

            self.shutdown()

# ============================================================
# MAIN
# ============================================================

def main():

    Logger.info(f"[BOOT] {VERSION}")

    input_name = PortResolver.resolve_input_port()

    output_name = PortResolver.resolve_output_port()

    with (
        mido.open_input(input_name) as inport,
        mido.open_output(output_name) as outport
    ):

        runtime = Runtime(
            inport,
            outport
        )

        runtime.loop()

# ============================================================
# ENTRY
# ============================================================

if __name__ == "__main__":

    try:

        main()

    except Exception as ex:

        Logger.error(f"[FATAL] {ex}")

        traceback.print_exc()

        input("Press Enter to exit...")