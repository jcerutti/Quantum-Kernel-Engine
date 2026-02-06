from qiskit_ibm_runtime import QiskitRuntimeService, Session
from qiskit import QuantumCircuit

class QPU_QiskitAdapter:
    def __init__(self, backend_name):
        self.service = QiskitRuntimeService()
        self.backend = self.service.backend(backend_name)
        self.circuit = None

    def is_hardware(self):
        return True

    def create_circuit(self, qubits, cbits):
        self.circuit = QuantumCircuit(qubits, cbits)

    def apply_gate(self, gate, targets):
        if gate == "h":
            self.circuit.h(targets[0])
        elif gate == "cx":
            self.circuit.cx(targets[0], targets[1])
        elif gate == "x":
            self.circuit.x(targets[0])

    def run(self):
        with Session(self.service, backend=self.backend) as session:
            job = session.run(self.circuit)
            return job.result().get_counts()

    def supports_gate(self, gate):
        return gate in self.backend.operation_names
