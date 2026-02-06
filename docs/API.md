📘 docs/API.md
# Quantum Kernel Engine — API Reference

This document describes the **public API and extension points**
of the Quantum Kernel Engine.

The engine is designed to be **backend-agnostic** and extensible.

---

## Core Concepts

- **Job**: Declarative quantum program
- **Kernel**: Entry point
- **Executor**: Runtime execution
- **Dispatcher**: Gate / pulse routing
- **QPU Adapter**: Hardware abstraction

---

## 1️⃣ Job Format

```python
job = {
    "qubits": int,
    "cbits": int,
    "program": [
        {"type": "gate", "name": "H", "targets": [0]},
        {"type": "gate", "name": "CX", "targets": [0, 1]},
        {"type": "measure"}
    ]
}```

Supported step types
Type	Description
gate	Quantum gate execution
measure	Measurement + collapse
2️⃣ QuantumKernel

Location: core/QuantumKernel.py

Responsibilities

Entry point for job execution

Scheduling delegation

Result collection

Public API
kernel = QuantumKernel(scheduler, executor)
result = kernel.run(job)

3️⃣ QuantumScheduler

Location: scheduler/QuantumScheduler.py

Responsibilities

Job ordering

Execution policy

Multi-QPU extension point

Public API
scheduler.schedule(job)

4️⃣ CircuitExecutor

Location: core/CircuitExecutor.py

Responsibilities

Step-by-step execution

Feedback handling

Error correction hooks

Visualization hooks

Public API
executor.execute(job)

Execution Flow

Gate dispatch

Pulse execution (optional)

Error correction

Measurement

Classical feedback

Visualization update

5️⃣ GateDispatcher

Location: core/GateDispatcher.py

Responsibilities

Route gates to:

Pulse backend

QPU backend

Gate mapping via GateMapper

Public API
dispatcher.dispatch(gate_name, targets)

6️⃣ GateMapper

Location: core/GateMapper.py

Responsibilities

Logical → Physical gate mapping

Backend compatibility translation

Example
mapped_gate = mapper.map_gate("CX")

7️⃣ QPU Interface

Location: hardware/QPUInterface.py

Required Adapter Methods
create_circuit(qubits, cbits)
apply_gate(gate, targets)
run()


Adapters must implement all methods.

8️⃣ Hardware Adapters
IBM (Qiskit)

File: hardware/QPU_QiskitAdapter.py

Uses Qiskit Runtime

Supports real hardware & simulators

Rigetti

File: hardware/QPU_PyQuilAdapter.py

Uses Quil / pyQuil

IonQ

File: hardware/QPU_IonQAdapter.py

Uses IonQ remote API

9️⃣ Pulse Subsystem
PulseSimulator

File: hardware/PulseSimulator.py

Used when pulse execution is enabled.

Pulse Backends
hardware/pulse/
 ├─ SimPulseBackend.py
 ├─ IBMPulseBackend.py

🔁 Classical Feedback

File: hybrid/ClassicalBridge.py

Allows conditional execution based on measurement outcomes.

if bridge.feedback(bit):
    dispatcher.dispatch("X", [0])

🧬 Error Correction

File: error/ErrorCorrection.py

API
ec.check_and_correct(qpu)

👁 Visualization
ASCII Timeline

File: visualization/AsciiTimelineViewer.py

Terminal-based execution timeline.

Live State Viewer

File: visualization/LiveStateViewer.py

Backend-agnostic state rendering.

Web UI

File: web/app.py

Real-time execution events via web interface.

🔌 Extension Points

You can extend the engine by implementing:

New QPU adapters

New pulse backends

Custom schedulers

Advanced error correction modules

⚠️ Notes

The engine does not enforce hardware limitations

Capability discovery is planned

Adapters must validate backend constraints

📌 Versioning

Current status: ALPHA

Public API may evolve until v1.0