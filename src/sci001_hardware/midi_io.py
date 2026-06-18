"""
SCI001 MIDI I/O

Thin, safe wrappers around mido for opening input and output ports.

VERSION: v1.0.0
BASELINE: prototypes and SCI001 design
"""

from typing import ContextManager, Optional
import logging

import mido

log = logging.getLogger(__name__)
log.addHandler(logging.NullHandler())


def open_input(port_name: str, virtual: bool = False):
    """
    Open and return a mido input port.

    The returned object is a context manager (mido port) and should be used
    with a 'with' statement or closed explicitly.

    Args:
        port_name: Exact port name as returned by mido.get_input_names().
        virtual: If True, create a virtual port (platform dependent).

    Returns:
        A mido input port object.

    Raises:
        OSError or ValueError on failure.
    """
    try:
        if virtual:
            log.info("Opening virtual input port: %s", port_name)
            return mido.open_input(port_name, virtual=True)
        log.info("Opening input port: %s", port_name)
        return mido.open_input(port_name)
    except Exception as exc:  # pragma: no cover - environment dependent
        log.exception("Failed to open input port '%s': %s", port_name, exc)
        raise


def open_output(port_name: str, virtual: bool = False):
    """
    Open and return a mido output port.

    Args:
        port_name: Exact port name as returned by mido.get_output_names().
        virtual: If True, create a virtual port (platform dependent).

    Returns:
        A mido output port object.

    Raises:
        OSError or ValueError on failure.
    """
    try:
        if virtual:
            log.info("Opening virtual output port: %s", port_name)
            return mido.open_output(port_name, virtual=True)
        log.info("Opening output port: %s", port_name)
        return mido.open_output(port_name)
    except Exception as exc:  # pragma: no cover - environment dependent
        log.exception("Failed to open output port '%s': %s", port_name, exc)
        raise
