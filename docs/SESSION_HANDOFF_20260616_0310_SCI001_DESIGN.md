SESSION_HANDOFF_20260616_0310_SCI001_DESIGN.md

Phase/Milestone:
SCI001 Hardware Foundation — Design Only

Date/Time:
2026-06-16 03:10 EDT

Summary:
- Project master prompt and SCI architecture confirmed.
- Execution Continuity Rule adopted to prevent drift.
- Project file structure and .bat structure creator defined and approved.
- SCI001 purpose: authoritative hardware layer (ports, LEDs, LCD, SysEx).
- Hardware ground truth captured:
  - LED CC map (B1–B8 + REC on channel 16).
  - Encoder, button, bank, row select, transport, speed dial, drum pad CC/notes.
  - LCD geometry and SysEx protocol (2×72 chars, no auto-wrap).
- SCI001 module signatures defined (no implementation):
  - hardware_registry.py
  - port_resolver.py
  - sysex_service.py
  - lcd_service.py
  - led_service.py
  - midi_io.py
  - hardware_api.py
- SCI001 validation harness interfaces defined:
  - Unit tests for ports, LEDService, LCDService.
  - SCI008 HardwareValidationHarness wrapping HardwareAPI.

Next Session Start Instructions:
- Re-read this handoff file to restore context.
- Verify that SCI001 signatures still match current requirements.
- Confirm no drift in hardware facts (LEDs, LCD, CC maps, ports).
- Next approved work should be:
  - Implement hardware_registry.py and port_resolver.py with minimal, safe code.
  - Wire HardwareAPI startup/shutdown using existing validated SysEx sequences.
- If any hardware or Cubase integration assumptions are missing, request clarification before coding.

Drift Prevention Notes:
- Do not change SCI001 responsibilities without explicit approval.
- Do not mix Cubase logic into SCI001; keep DAW concerns in SCI005.
- Use existing prototypes as behavioral reference; do not re-invent hardware behavior.
