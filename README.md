![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![Status](https://img.shields.io/badge/status-alpha-orange)
![License](https://img.shields.io/badge/license-MIT-green)

⚛️ Quantum Kernel Engine

A modular, backend-agnostic quantum execution engine designed to run the same quantum job on:

Simulators

Real quantum hardware

Pulse-level backends

With support for classical feedback, error correction, and real-time visualization.

This is a runtime / execution layer, not a framework tied to a single provider.

🚀 Features

✔ Gate-level execution

✔ Pulse-level execution (OpenPulse-style)

✔ Classical feedback loops

✔ Error correction & mitigation hooks

✔ ASCII timeline (terminal Gantt view)

✔ Live quantum state viewer

✔ Web UI (real-time execution events)

✔ Pluggable hardware adapters

🧠 Architecture Overview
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
 └─ Measurement + feedback
 ↓
QPU Adapter (Simulator / Real Hardware)


Each layer is replaceable and provider-agnostic.

🔌 Supported Backends
Simulators

Statevector simulator

Density matrix simulator (with noise)

Pulse simulator

Real Hardware (via adapters)

IBM → Qiskit Runtime

Rigetti → Quil / pyQuil

IonQ → Remote API

Custom hardware → FPGA / AWG / ADC

Minimal required adapters for real hardware:

QPU_QiskitAdapter

QPU_PyQuilAdapter

QPU_IonQAdapter

🧪 Example Job
job = {
    "qubits": 2,
    "cbits": 2,
    "program": [
        {"type": "gate", "name": "H", "targets": [0]},
        {"type": "gate", "name": "CX", "targets": [0, 1]},
        {"type": "measure"}
    ]
}


Run it with:

python main.py

📊 Visualization
Terminal

ASCII Gantt-style timeline

Live execution steps

Error correction & feedback markers

Web UI

Real-time execution events

Gate / pulse / measurement tracking

Backend-agnostic event stream

🧬 Pulse-Level Execution

When pulse mode is enabled:

Gates are mapped to pulse primitives

Backend decides waveform & timing

Compatible with OpenPulse-style backends

Supports simulated and real pulse execution

🛠 Configuration

All behavior is controlled via config.yaml:

Hardware provider selection

Backend name

Pulse enable / disable

Classical feedback

Error correction thresholds

Visualization options

No code changes required.

## 🤖 Machine Learning Integration (Optional)

The engine supports optional **machine learning / heuristic policies**
for adaptive quantum execution.

ML is treated as a **decision plugin**, not part of the core runtime.

### Supported ML Use Cases

- Gate optimization
- Error mitigation
- Classical feedback control

### Design Principles

- ML is optional
- Kernel remains ML-agnostic
- Policies are pluggable
- Heuristics and ML share the same interface

### Example: Feedback Policy

```python
from ml.FeedbackPolicy import FeedbackPolicy
bridge = ClassicalBridge(FeedbackPolicy())```


🔥 Roadmap

Automatic gate capability discovery per backend

Real hardware error-correction validation

Multi-QPU scheduling

Remote job streaming

Web UI expansion (job control & inspection)

⚠️ Disclaimer

This engine is hardware-agnostic by design.

Real hardware execution requires the corresponding adapter
and valid provider credentials.

To support the project <3
https://www.paypal.me/jcerutti24