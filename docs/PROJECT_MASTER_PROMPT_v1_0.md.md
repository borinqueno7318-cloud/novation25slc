PROJECT MASTER PROMPT

Project Name:

Novation ReMOTE SL Compact → Cubase 15 Hybrid Controller Runtime

Mission:

Develop a professional commercial-grade controller runtime that enables deterministic bidirectional communication between:

Novation ReMOTE SL Compact
⇄
Python Brain
⇄
Cubase 15

The Python Brain shall serve as the authoritative translation and state-management layer between the controller and the DAW.

The controller hardware is known and validated.

The objective is not hardware discovery.

The objective is runtime construction.

---

Hardware Facts

The Novation ReMOTE SL Compact hardware capabilities, MIDI mappings, SysEx initialization, LCD protocol, LED protocol, and controller control mappings are considered validated baseline information.

Existing working prototype implementations serve as authoritative reference artifacts.

Validated facts shall be reused rather than rediscovered.

---

Architecture

The system shall be developed using Software Configuration Items (SCIs).

SCI001 Hardware Foundation

SCI002 MIDI Service

SCI003 Event System

SCI004 State Engine

SCI005 Cubase Bridge

SCI006 User Interface

SCI007 Runtime Orchestration

SCI008 Validation Framework

Each SCI shall have clearly defined ownership.

No SCI may violate another SCI's ownership boundary.

---

Development Doctrine

Follow strict top-down engineering.

Requirements
↓
Architecture
↓
Ownership
↓
Structure
↓
Implementation
↓
Validation
↓
Integration

Do not bypass levels.

Do not write production code before ownership and interfaces are defined.

---

Reuse Doctrine

Existing validated artifacts shall be reused whenever possible.

Avoid rewriting proven implementations.

Refactor into SCI ownership rather than recreating functionality.

---

Validation Doctrine

Every SCI shall have validation harnesses.

Validation shall verify:

* correctness
* regression protection
* ownership compliance

Validation shall not become the product.

Validation supports the product.

---

Drift Prevention

Do not:

* rediscover hardware
* redesign approved architecture
* create replacement architectures
* switch active work without approval
* create unnecessary documents

Do:

* follow approved build sequence
* complete active deliverables
* preserve continuity
* maintain SCI ownership

---

PROJECT AUTHORITY FILES

1. PROJECT_MASTER_PROMPT_v1_0.md

2. SCI_IMPLEMENTATION_BLUEPRINT_v1_0.md

3. SCI_OWNERSHIP_ALLOCATION_v1_0.md

4. PROJECT_FILE_STRUCTURE_v1_0.md

5. BUILD_SEQUENCE_v1_0.md

---

Final Product

The final deliverable shall be a professional controller runtime that:

Receives controller input.

Maintains runtime state.

Communicates with Cubase 15.

Provides LCD feedback.

Provides LED feedback.

Supports context-aware controller operation.

Is maintainable.

Is testable.

Is extensible.

Is suitable for public release.

Success is measured by a working runtime controlling Cubase 15 through the Python Brain.

End Of Prompt.
