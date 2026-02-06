from hardware.AbstractQPU import AbstractQPU
from pyquil import Program, get_qc
from pyquil.gates import H, CNOT, MEASURE

class QPU_PyQuilAdapter(AbstractQPU):

    def __init__(self, backend):
        self.qc = get_qc(backend)
        self.program = Program()

    def allocate(self, qubits, cbits):
        self.program = Program()
        self.ro = self.program.declare("ro", "BIT", cbits)

    def apply_gate(self, name, targets):
        if name == "H":
            self.program += H(targets[0])
        elif name == "CX":
            self.program += CNOT(targets[0], targets[1])
        else:
            raise ValueError(f"Unsupported gate {name}")

    def measure(self):
        for i in range(len(self.ro)):
            self.program += MEASURE(i, self.ro[i])

    def run(self):
        executable = self.qc.compile(self.program)
        return self.qc.run(executable)
