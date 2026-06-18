"""
Unit tests for sysex_service.py using a dummy outport.
"""

import pytest
import sci001_hardware.sysex_service as sysex_service


class DummyOut:
    def __init__(self):
        self.sent = []

    def send(self, msg):
        # mido.Message('sysex', data=...) has .data attribute
        self.sent.append(msg)


def test_build_lcd_write_and_send(monkeypatch):
    out = DummyOut()

    # Build a two-line payload and ensure framing
    payload = sysex_service.build_lcd_write("HELLO", "WORLD")
    assert payload[0] == 0xF0
    assert payload[-1] == 0xF7

    # Monkeypatch mido.Message to a simple object for send
    class DummyMsg:
        def __init__(self, type_, data):
            self.type = type_
            self.data = data

    class DummyMido:
        @staticmethod
        def Message(kind, data):
            return DummyMsg(kind, data)

    monkeypatch.setattr("sci001_hardware.sysex_service.mido", DummyMido)
    sysex_service.send_sysex(out, payload, label="TEST")
    assert len(out.sent) == 1
    assert out.sent[0].type == "sysex"
