import math
import random
import cmath
from collections import Counter
from hardware.QPUInterface import QPUInterface

class QPU_Simulator(QPUInterface):

    def __init__(self, shots=1024):
        self.shots = shots

    def create_circuit(self, qubits, cbits):
        self.qubits = qubits
        self.state = [0j] * (2 ** qubits)
        self.state[0] = 1.0 + 0j  # |00...0>

    def apply_gate(self, gate, targets):
        if gate == "H":
            self._hadamard(targets[0])
        elif gate == "X":
            self._pauli_x(targets[0])
        elif gate == "CX":
            self._cnot(targets[0], targets[1])
        else:
            raise ValueError(f"Unsupported gate {gate}")

    def measure_all(self):
        pass  # measurement happens in run()

    def run(self):
        probs = [abs(a) ** 2 for a in self.state]
        outcomes = Counter()

        for _ in range(self.shots):
            r = random.random()
            cumulative = 0
            for i, p in enumerate(probs):
                cumulative += p
                if r <= cumulative:
                    bitstring = format(i, f"0{self.qubits}b")
                    outcomes[bitstring] += 1
                    break

        return outcomes

    # ---------- GATES ----------

    def _hadamard(self, q):
        size = len(self.state)
        for i in range(size):
            if ((i >> q) & 1) == 0:
                j = i | (1 << q)
                a, b = self.state[i], self.state[j]
                self.state[i] = (a + b) / math.sqrt(2)
                self.state[j] = (a - b) / math.sqrt(2)

    def _pauli_x(self, q):
        size = len(self.state)
        for i in range(size):
            if ((i >> q) & 1) == 0:
                j = i | (1 << q)
                self.state[i], self.state[j] = self.state[j], self.state[i]

    def _cnot(self, control, target):
        size = len(self.state)
        for i in range(size):
            if ((i >> control) & 1) == 1 and ((i >> target) & 1) == 0:
                j = i | (1 << target)
                self.state[i], self.state[j] = self.state[j], self.state[i]
