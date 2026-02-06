main.py performs:

Loads config.yaml

Selects hardware backend (simulator or real QPU)

Initializes optional subsystems (pulse, feedback, EC, visualization)

Submits a quantum job to the kernel

Executes the job step-by-step

Displays live execution output

Example Output

ASCII execution timeline in terminal

Live quantum state updates

Web UI (if enabled)

Final measurement result

🧩 main.py Responsibilities

main.py is intentionally thin.

It is responsible only for:

Configuration loading

Dependency wiring

Backend selection

Job submission

All execution logic lives inside the kernel.

🧪 Custom Jobs

You can define your own job directly in main.py:

job = {
    "qubits": 3,
    "cbits": 3,
    "program": [
        {"type": "gate", "name": "H", "targets": [0]},
        {"type": "gate", "name": "CX", "targets": [0, 1]},
        {"type": "gate", "name": "CX", "targets": [1, 2]},
        {"type": "measure"}
    ]
}

⚙ Execution Control

Execution behavior is controlled via config.yaml:

Option	Description
hardware.provider	Select backend
execution.pulse	Enable pulse execution
execution.feedback	Enable classical feedback
execution.timing	Enable step delays
visualization.live_state	Live state viewer
visualization.web	Web UI
🖥 Web UI

If enabled, the Web UI runs at:

http://localhost:5000


It displays:

Gate execution

Pulses

Measurements

Feedback

Timeline events

🛑 Stopping Execution

Execution stops automatically when the job completes.

Press ENTER to close the process if prompted.

Execution Flow

Load config.yaml

Select QPU backend

Initialize optional subsystems:

Pulse

Classical feedback

Error correction

Visualization

Build dispatcher and executor

Submit job to kernel

Execute and return results

Why No CLI Arguments?

The engine intentionally avoids CLI arguments at this stage.

Reasons:

Reproducibility

Declarative configuration

Easier hardware switching

Scriptable workflows

CLI support is planned for future releases.

Custom Integration

For advanced usage:

Import QuantumKernel

Build your own executor

Submit jobs programmatically

from core.QuantumKernel import QuantumKernel

Future CLI (Planned)

A future CLI will support:

qkernel run job.yaml
qkernel list-backends
qkernel capabilities ibm


Without breaking main.py.