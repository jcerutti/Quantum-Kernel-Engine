import numpy as np
import random
from collections import Counter
from hardware.QPUInterface import QPUInterface

class QPU_DensitySimulator(QPUInterface):

    def __init__(self, shots=1024, noise=0.02):
        self.shots = shots
        self.noise = noise

    def create_circuit(self, qubits, cbits):
        self.qubits = qubits
        dim = 2 ** qubits
        self.rho = np.zeros((dim, dim), dtype=complex)
        self.rho[0, 0] = 1.0  # |00><00|

    def apply_gate(self, gate, targets):
        U = self._gate_matrix(gate, targets)
        self.rho = U @ self.rho @ U.conj().T
        self._apply_depolarizing_noise()

    def measure_all(self):
        pass

    def run(self):
        probs = np.real(np.diag(self.rho))
        outcomes = Counter()

        for _ in range(self.shots):
            state = random.choices(range(len(probs)), probs)[0]
            bitstring = format(state, f"0{self.qubits}b")
            outcomes[bitstring] += 1

        return outcomes

    # ---------- NOISE ----------

    def _apply_depolarizing_noise(self):
        dim = len(self.rho)
        identity = np.eye(dim) / dim
        self.rho = (1 - self.noise) * self.rho + self.noise * identity

    # ---------- GATES ----------

    def _gate_matrix(self, gate, targets):
        I = np.eye(2)
        X = np.array([[0, 1], [1, 0]])
        H = (1 / np.sqrt(2)) * np.array([[1, 1], [1, -1]])

        if gate == "H":
            return self._expand(H, targets[0])
        if gate == "X":
            return self._expand(X, targets[0])
        if gate == "CX":
            return self._cnot_matrix(targets[0], targets[1])

        raise ValueError("Unsupported gate")

    def _expand(self, U, target):
        ops = []
        for q in range(self.qubits):
            ops.append(U if q == target else np.eye(2))
        result = ops[0]
        for op in ops[1:]:
            result = np.kron(result, op)
        return result

    def _cnot_matrix(self, c, t):
        dim = 2 ** self.qubits
        U = np.zeros((dim, dim))
        for i in range(dim):
            j = i ^ (1 << t) if ((i >> c) & 1) else i
            U[j, i] = 1
        return U
