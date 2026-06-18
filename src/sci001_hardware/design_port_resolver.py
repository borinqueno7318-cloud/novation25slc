"""
SCI001 Port Resolver

Resolves MIDI input/output ports for the SL Compact.
"""

from typing import Sequence


def list_input_ports() -> Sequence[str]:
    ...


def list_output_ports() -> Sequence[str]:
    ...


def resolve_input_port(preferred_names: Sequence[str] | None = None) -> str:
    ...


def resolve_output_port(preferred_names: Sequence[str] | None = None) -> str:
    ...
