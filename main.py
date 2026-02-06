import yaml
import os
import threading

from core.QuantumKernel import QuantumKernel
from core.CircuitExecutor import CircuitExecutor
from core.GateDispatcher import GateDispatcher
from core.GateMapper import GateMapper
from scheduler.QuantumScheduler import QuantumScheduler

from hardware.QPU_Simulator import QPU_Simulator
from hardware.QPU_DensitySimulator import QPU_DensitySimulator
from hardware.PulseSimulator import PulseSimulator

from hybrid.ClassicalBridge import ClassicalBridge
from error.ErrorCorrection import ErrorCorrection

from visualization.LiveStateViewer import LiveStateViewer
from visualization.AsciiTimelineViewer import AsciiTimelineViewer
from visualization.WebEventEmitter import WebEventEmitter
from web.app import start_web

# ML (opcional)
from ml.FeedbackPolicy import FeedbackPolicy
from ml.ErrorMitigationModel import ErrorMitigationModel

# -----------------------------
# Load config
# -----------------------------
with open("config.yaml") as f:
    cfg = yaml.safe_load(f)

print("Starting Quantum Kernel...\n")

# -----------------------------
# QPU selection
# -----------------------------
provider = cfg["hardware"]["provider"]

if provider == "sim":
    sim_cfg = cfg["simulator"]

    if sim_cfg["type"] == "state":
        qpu = QPU_Simulator(shots=sim_cfg["shots"])
    else:
        qpu = QPU_DensitySimulator(
            shots=sim_cfg["shots"],
            noise=sim_cfg["noise"]
        )

elif provider == "ibm":
    from hardware.QPU_QiskitAdapter import QPU_QiskitAdapter
    qpu = QPU_QiskitAdapter(cfg["hardware"]["backend"])

elif provider == "rigetti":
    from hardware.QPU_PyQuilAdapter import QPU_PyQuilAdapter
    qpu = QPU_PyQuilAdapter(cfg["hardware"]["backend"])

elif provider == "ionq":
    from hardware.QPU_IonQAdapter import QPU_IonQAdapter
    qpu = QPU_IonQAdapter(cfg["hardware"]["backend"])

else:
    raise ValueError(f"Unknown hardware provider: {provider}")

# -----------------------------
# ML policies (opcional)
# -----------------------------
ml_enabled = cfg.get("ml", {}).get("enabled", False)

ml_feedback_policy = FeedbackPolicy() if ml_enabled else None
ml_error_policy = ErrorMitigationModel() if ml_enabled else None

# -----------------------------
# Optional subsystems
# -----------------------------
pulse = PulseSimulator() if cfg["execution"]["pulse"] else None

bridge = ClassicalBridge(ml_feedback_policy) \
    if cfg["execution"]["feedback"] else None

viewer = LiveStateViewer() \
    if cfg["visualization"]["live_state"] else None

ec = ErrorCorrection(
    cfg["error_correction"]["threshold"],
    ml_error_policy
) if cfg["error_correction"]["enabled"] else None

ascii_viewer = AsciiTimelineViewer(
    step_delay_ms=cfg["execution"]["step_delay_ms"]
)

# -----------------------------
# Web UI (optional)
# -----------------------------
web_emitter = None
if cfg.get("debug", {}).get("ascii_timeline", False):
    web_emitter = WebEventEmitter()
    threading.Thread(
        target=start_web,
        args=(web_emitter,),
        daemon=True
    ).start()

# -----------------------------
# Dispatcher and Executor
# -----------------------------
mapper = GateMapper(provider)

dispatcher = GateDispatcher(
    qpu=qpu,
    pulse=pulse,
    mapper=mapper
)

executor = CircuitExecutor(
    qpu=qpu,
    dispatcher=dispatcher,
    bridge=bridge,
    viewer=viewer,
    ec=ec,
    exec_cfg=cfg["execution"],
    ascii_viewer=ascii_viewer,
    web_emitter=web_emitter
)

kernel = QuantumKernel(
    QuantumScheduler(),
    executor
)

# -----------------------------
# Job definition
# -----------------------------
job = {
    "qubits": 2,
    "cbits": 2,
    "program": [
        {"type": "gate", "name": "H", "targets": [0]},
        {"type": "gate", "name": "CX", "targets": [0, 1]},
        {"type": "measure"}
    ]
}

# -----------------------------
# Run the job
# -----------------------------
result = kernel.run(job)
print("\n[RESULT]", result)

input("\n[Press ENTER to exit]")
os.system("pause")
