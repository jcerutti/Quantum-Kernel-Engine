# Quantum Kernel Engine — Architecture

This document describes the internal architecture of the Quantum Kernel Engine,
its execution model, and extension philosophy.

The design goal is:
➡ **Hardware-agnostic, runtime-driven quantum execution**

---

## High-Level Overview

Job
↓
QuantumKernel
↓
QuantumScheduler
↓
CircuitExecutor
↓
GateDispatcher ──► GateMapper
│
├─ Gate execution
├─ Pulse execution
├─ Measurement
├─ Classical feedback
└─ Error correction
↓
QPU Adapter (Simulator / Real Hardware)


---

## Core Design Principles

### 1. Backend Agnosticism
No part of the core assumes:
- Specific gate sets
- Timing models
- Measurement semantics
- Provider SDKs

All hardware logic lives in **QPU adapters**.

---

### 2. Runtime-Driven Execution
Execution is **step-by-step**, not compiled-only:
- Enables feedback
- Enables live visualization
- Enables error correction loops

---

### 3. Separation of Concerns

| Layer | Responsibility |
|-----|---------------|
Kernel | Entry point, orchestration |
Scheduler | Execution policy |
Executor | Runtime logic |
Dispatcher | Routing & mapping |
QPU Adapter | Hardware interface |

---

## Execution Flow (Detailed)

### 1️⃣ Job Submission
```python
kernel.run(job)

2️⃣ Scheduling

scheduler.schedule(job)

3️⃣ Circuit Initialization

qpu.create_circuit(qubits, cbits)```

4️⃣ Step Execution Loop

For each step:

    Dispatch gate / pulse

    Apply error correction

    Render live state

    Update timeline

    Handle feedback

Pulse-Level Execution

When pulse mode is enabled:

GateDispatcher
 ├─ maps gate
 ├─ checks pulse support
 └─ routes to PulseController

Pulse backends decide:

    Waveform shape

    Timing

    Hardware constraints

Classical Feedback Loop

Measurement
 ↓
ClassicalBridge
 ↓
Conditional Gate Dispatch

Feedback is synchronous and deterministic.
Error Correction

Error correction is:

    Optional

    Pluggable

    Backend-aware

Executor
 └─ ec.check_and_correct(qpu)

Hardware adapters may:

    Reject unsupported EC

    Downgrade to mitigation

Visualization Layer

Visualization is non-invasive:

    Observes execution

    Never controls logic

Supported:

    ASCII timeline

    Live state viewer

    Web UI (event-driven)

Extension Strategy

You can extend the system by adding:

    New QPU adapters

    New pulse backends

    New schedulers

    New visualization layers

Core logic never changes.
Stability

Current stage: ALPHA

Architectural contracts are stable, APIs may evolve.