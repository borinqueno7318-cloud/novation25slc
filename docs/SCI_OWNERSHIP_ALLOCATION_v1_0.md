# SCI_OWNERSHIP_ALLOCATION_v1_0

Version: 1.0

Status: APPROVED BASELINE

Project:
Novation ReMOTE SL Compact → Cubase 15 Controller Runtime

Date:
2026-06-13

---

# PURPOSE

Define ownership boundaries for every Software Configuration Item (SCI).

Ownership boundaries are authoritative.

No SCI may perform responsibilities assigned to another SCI.

This prevents:

* Architecture Drift
* Authority Drift
* Reasoning Drift
* Execution Drift

---

# SCI001 HARDWARE FOUNDATION

Purpose:

Provide deterministic communication with the Novation ReMOTE SL Compact.

Owns:

* Port Resolution
* MIDI Input Ports
* MIDI Output Ports
* SysEx Transmission
* LCD Communication
* LED Communication
* Hardware Initialization
* Hardware Shutdown
* Hardware Registry

Files:

* hardware_registry.py
* port_resolver.py
* midi_receiver.py
* sysex_service.py
* lcd_service.py
* led_service.py

Does NOT Own:

* MIDI Parsing
* Event Logic
* Controller State
* Cubase Communication

---

# SCI002 MIDI SERVICE

Purpose:

Convert raw MIDI data into parsed messages.

Owns:

* MIDI Parsing
* Message Classification
* Input Management
* Output Management

Files:

* midi_service.py
* input_manager.py
* output_manager.py
* message_parser.py

Does NOT Own:

* Hardware Access
* Controller Behavior
* Cubase Logic

---

# SCI003 EVENT SYSTEM

Purpose:

Convert parsed MIDI into normalized controller events.

Owns:

* Event Definitions
* Event Factory
* Event Router
* Event Contracts

Files:

* event_types.py
* event_factory.py
* event_router.py
* event_contracts.py

Does NOT Own:

* Controller State
* Cubase Translation

---

# SCI004 STATE ENGINE

Purpose:

Maintain controller behavior and operational modes.

Owns:

* Mode Management
* Context Management
* Navigation State
* Runtime State

Files:

* state_engine.py
* mode_manager.py
* context_manager.py
* navigation_manager.py

Does NOT Own:

* Hardware Communication
* Cubase Communication

---

# SCI005 CUBASE BRIDGE

Purpose:

Translate controller intent into Cubase operations.

Owns:

* Mixer Translation
* Track Translation
* Device Translation
* Navigation Translation
* Transport Translation

Files:

* cubase_bridge.py
* mixer_layer.py
* track_layer.py
* device_layer.py
* navigation_layer.py
* transport_layer.py

Does NOT Own:

* Hardware Access
* LCD Rendering
* LED Rendering

---

# SCI006 USER INTERFACE

Purpose:

Generate user feedback.

Owns:

* LCD Rendering
* LED Rendering
* Feedback Presentation

Files:

* lcd_renderer.py
* led_renderer.py
* feedback_engine.py

Does NOT Own:

* State Decisions
* Cubase Logic

---

# SCI007 RUNTIME

Purpose:

Coordinate all SCI operation.

Owns:

* Startup
* Shutdown
* Scheduling
* Health Monitoring
* Service Coordination

Files:

* runtime.py
* scheduler.py
* startup.py
* shutdown.py

Does NOT Own:

* Business Logic

---

# SCI008 VALIDATION

Purpose:

Provide independent verification.

Owns:

* Unit Tests
* Integration Tests
* Regression Tests
* Validation Reports

Does NOT Own:

* Runtime Operation

---

# OWNERSHIP RULE

A SCI may only operate within its assigned ownership boundary.

Violation of ownership constitutes architecture drift.

End Of Document
