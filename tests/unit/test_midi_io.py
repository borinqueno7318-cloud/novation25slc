"""
Unit tests for midi_io.py using a simple mido mock.

These tests do not require physical MIDI hardware.
"""

import builtins
import types
import pytest

import sci001_hardware.midi_io as midi_io


class DummyPort:
    def __init__(self, name):
        self.name = name
        self.sent = []

    def send(self, msg):
        self.sent.append(msg)


def test_open_input_and_output_monkeypatch(monkeypatch):
    # Monkeypatch mido.open_input/open_output to return DummyPort
    dummy_in = DummyPort("in")
    dummy_out = DummyPort("out")

    class DummyMido:
        @staticmethod
        def open_input(name, virtual=False):
            return dummy_in

        @staticmethod
        def open_output(name, virtual=False):
            return dummy_out

    monkeypatch.setattr("sci001_hardware.midi_io.mido", DummyMido)
    inport = midi_io.open_input("any")
    outport = midi_io.open_output("any")
    assert inport is dummy_in
    assert outport is dummy_out
