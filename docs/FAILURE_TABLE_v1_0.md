# FAILURE_TABLE_v1_0

Version: 1.0

Purpose:

Prevent recurring project failures.

---

# FAILURE 001

Name:

Reasoning Drift

Description:

Ignoring established project knowledge.

Prevention:

Read:

* SCI Blueprint
* Ownership Allocation
* Session Handoff

Before development.

---

# FAILURE 002

Name:

Authority Drift

Description:

SCI performs work owned by another SCI.

Prevention:

Verify ownership before implementation.

---

# FAILURE 003

Name:

Execution Continuity Drift

Description:

Approved work abandoned before completion.

Prevention:

Complete current work before starting new work.

---

# FAILURE 004

Name:

Artifact Proliferation

Description:

Creating documents not supporting current deliverable.

Prevention:

Every artifact must support active deliverable.

---

# FAILURE 005

Name:

Generic MIDI Investigation

Description:

Treating 25SLC as unknown hardware.

Prevention:

Use Hardware Registry.

Hardware already known.

---

# FAILURE 006

Name:

Prototype Driven Architecture

Description:

Creating architecture around code.

Prevention:

Architecture drives implementation.

---

# FAILURE 007

Name:

Implementation Before Design

Description:

Writing code before architecture approval.

Prevention:

Blueprint approval required.

---

# FAILURE 008

Name:

Validation Bypass

Description:

Skipping SCI validation.

Prevention:

Validation mandatory before next SCI.

---

# FAILURE 009

Name:

Cubase Leakage

Description:

Cubase logic appears below SCI005.

Prevention:

Cubase ownership restricted to SCI005.

---

# FAILURE 010

Name:

Hardware Leakage

Description:

SCI above SCI001 accesses hardware directly.

Prevention:

SCI001 exclusive hardware ownership.

---

# SUCCESS CONDITION

Architecture
↓
Ownership
↓
Implementation
↓
Validation
↓
Integration
↓
Release

End Of Document
