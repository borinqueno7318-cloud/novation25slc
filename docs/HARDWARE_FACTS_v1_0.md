Novation ReMOTE SL Compact — Hardware Facts (v1.0)

LEDs:
- B1 = 0x51 (81)
- B2 = 0x53 (83)
- B3 = 0x55 (85)
- B4 = 0x54 (84)
- B5 = 0x50 (80)
- B6 = 0x52 (82)
- B7 = 0x56 (86)
- B8 = 0x57 (87)
- REC = 0x4C (76)
- LED channel: MIDI channel 16 (0-based channel 15)

Encoders (relative):
- Bank A: CC 64-71 (0x40-0x47) — relative 63/65 (Pan)
- Bank B: CC 92-99 (0x5C-0x63) — relative 63/65 (Sends)
- Bank C: CC 16-23 (0x10-0x17) — relative 63/65 (Volume)
- Bank D: CC 24-31 (0x18-0x1F) — relative 63/65 (Macros)

Buttons (momentary):
- B1 row: CC 32-39 (Mute)
- B2 row: CC 40-47 (Solo)
- B3 row: CC 48-55 (Arm)
- B4 row: CC 56-63 (Device)

Bank selectors:
- Encoder banks: CC 81, 83, 85, 106 (A, B, C, D)
- Button banks: CC 80, 82, 86, 87 (B1-B4)

Row select:
- 90 (0x5A) Encoder/F1
- 91 (0x5B) Buttons/F2

Transport:
- CC 72-77 (0x48-0x4D)

Page:
- 88 (0x58) Page Up
- 89 (0x59) Page Down

Pads toggle:
- 84 (0x54)

Speed dial:
- Turn: CC 102 (0x66) (1=CW, 65=CCW)
- Press: CC 101 (0x65)

Drum pads:
- MIDI notes 36-43 (N36-N43)

LCD (Automap):
- 2 rows × 72 columns (0–71)
- Total 144 characters
- ASCII 0x00–0x7F only
- No auto-wrap; silent truncation
- SysEx header: F0 00 20 29 03 03 12 00 02 00
- CMD LCD = 02h; subcommands: 01 cursor, 02 clear, 04 text (04 ASCII... 00)
- ONLINE required for LCD writes:
  - Online: F0 00 20 29 03 03 12 00 02 00 01 01 F7
  - Offline: F0 00 20 29 03 03 12 00 02 00 01 00 F7

Ports (preferred):
- Input candidates: "Remote SL Compact", "MIDIIN2", "MIDIIN3"
- Output candidates: "MIDIOUT2", "MIDIOUT3", "Remote SL Compact"

Provenance:
- Derived from validated prototypes and user-supplied ground truth.
