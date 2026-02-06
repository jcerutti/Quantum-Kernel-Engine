class QPU_CustomHardware:
    def __init__(self, awg, adc):
        self.awg = awg
        self.adc = adc

    def apply_gate(self, gate, targets):
        pulse = self.compile_gate_to_pulse(gate, targets)
        self.awg.send(pulse)

    def run(self):
        return self.adc.read()
