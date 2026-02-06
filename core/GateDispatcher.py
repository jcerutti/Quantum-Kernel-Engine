class GateDispatcher:
    def __init__(self, qpu, pulse=None, mapper=None):
        self.qpu = qpu
        self.pulse = pulse
        self.mapper = mapper

    def dispatch(self, gate_name, targets):
        gate = self.mapper.map_gate(gate_name) if self.mapper else gate_name

        if hasattr(self.qpu, "supports_gate") and not self.qpu.supports_gate(gate):
            raise RuntimeError(f"Gate {gate} not supported by backend")

        if self.pulse:
            for t in targets:
                self.pulse.play(gate, t)
        else:
            self.qpu.apply_gate(gate, targets)
