"""
SCI001 Port Resolver

Resolve MIDI input/output port names for Novation ReMOTE SL Compact.

This module provides deterministic, configurable resolution with safe fallbacks.
It logs choices and raises clear exceptions when ports cannot be found.
"""

from typing import Iterable, List, Optional
import logging

import mido

from .hardware_registry import (
    PREFERRED_INPUT_PORT_NAMES,
    PREFERRED_OUTPUT_PORT_NAMES,
)

log = logging.getLogger(__name__)
log.addHandler(logging.NullHandler())


class PortResolutionError(RuntimeError):
    """Raised when a required MIDI port cannot be resolved."""


def list_input_ports() -> List[str]:
    """
    Return a list of available MIDI input port names.

    This is a thin wrapper around mido.get_input_names().
    """
    try:
        names = list(mido.get_input_names())
        log.debug("list_input_ports: found %d input ports", len(names))
        return names
    except Exception as exc:  # pragma: no cover - environment dependent
        log.exception("Failed to list MIDI input ports: %s", exc)
        return []


def list_output_ports() -> List[str]:
    """
    Return a list of available MIDI output port names.

    This is a thin wrapper around mido.get_output_names().
    """
    try:
        names = list(mido.get_output_names())
        log.debug("list_output_ports: found %d output ports", len(names))
        return names
    except Exception as exc:  # pragma: no cover - environment dependent
        log.exception("Failed to list MIDI output ports: %s", exc)
        return []


def _find_preferred(names: Iterable[str], preferred: Iterable[str]) -> Optional[str]:
    """
    Find the first exact or substring match in 'names' for any entry in 'preferred'.

    Matching strategy:
      1. Exact case-insensitive match
      2. Case-insensitive substring match
      3. None if no match
    """
    lower_names = [n.lower() for n in names]
    for p in preferred:
        if p is None:
            continue
        p_lower = p.lower()
        # Exact match
        for name, lname in zip(names, lower_names):
            if lname == p_lower:
                return name
        # Substring match
        for name, lname in zip(names, lower_names):
            if p_lower in lname:
                return name
    return None


def resolve_input_port(preferred_names: Optional[Iterable[str]] = None) -> str:
    """
    Resolve and return the best MIDI input port name.

    preferred_names: optional iterable of preferred names (ordered).
    If omitted, uses PREFERRED_INPUT_PORT_NAMES from hardware_registry.

    Raises PortResolutionError if no suitable port is found.
    """
    names = list_input_ports()
    if not names:
        raise PortResolutionError("No MIDI input ports available")

    preferred = list(preferred_names) if preferred_names else list(PREFERRED_INPUT_PORT_NAMES)
    log.info("[PORT SCAN] INPUTS")
    for idx, n in enumerate(names):
        log.info("IN  %d: %s", idx, n)

    match = _find_preferred(names, preferred)
    if match:
        log.info("[RESOLVE INPUT] Selected: %s", match)
        return match

    # Fallback: return first port that contains 'remote' or 'novation'
    for name in names:
        lname = name.lower()
        if "remote" in lname or "novation" in lname:
            log.info("[RESOLVE INPUT] Fallback selected: %s", name)
            return name

    # Final fallback: return first available port
    log.warning("[RESOLVE INPUT] No preferred port found; using first available: %s", names[0])
    return names[0]


def resolve_output_port(preferred_names: Optional[Iterable[str]] = None) -> str:
    """
    Resolve and return the best MIDI output port name.

    preferred_names: optional iterable of preferred names (ordered).
    If omitted, uses PREFERRED_OUTPUT_PORT_NAMES from hardware_registry.

    Raises PortResolutionError if no suitable port is found.
    """
    names = list_output_ports()
    if not names:
        raise PortResolutionError("No MIDI output ports available")

    preferred = list(preferred_names) if preferred_names else list(PREFERRED_OUTPUT_PORT_NAMES)
    log.info("[PORT SCAN] OUTPUTS")
    for idx, n in enumerate(names):
        log.info("OUT %d: %s", idx, n)

    match = _find_preferred(names, preferred)
    if match:
        log.info("[RESOLVE OUTPUT] Selected: %s", match)
        return match

    # Fallback: return first port that contains 'remote' or 'novation'
    for name in names:
        lname = name.lower()
        if "remote" in lname or "novation" in lname:
            log.info("[RESOLVE OUTPUT] Fallback selected: %s", name)
            return name

    # Final fallback: return first available port
    log.warning("[RESOLVE OUTPUT] No preferred port found; using first available: %s", names[0])
    return names[0]
