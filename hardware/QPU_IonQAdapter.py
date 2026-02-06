from hardware.AbstractQPU import AbstractQPU
import requests

class QPU_IonQAdapter(AbstractQPU):

    def __init__(self, backend, api_key=None):
        self.backend = backend
        self.api_key = api_key
        self.circuit = []

    def allocate(self, qubits, cbits):
        self.qubits = qubits
        self.cbits = cbits
        self.circuit = []

    def apply_gate(self, name, targets):
        self.circuit.append({
            "gate": name.lower(),
            "targets": targets
        })

    def measure(self):
        self.circuit.append({"gate": "measure"})

    def run(self):
        payload = {
            "target": self.backend,
            "lang": "json",
            "body": {
                "qubits": self.qubits,
                "circuit": self.circuit
            }
        }

        headers = {
            "Authorization": f"Bearer {self.api_key}"
        }

        r = requests.post(
            "https://api.ionq.co/v0.3/jobs",
            json=payload,
            headers=headers
        )

        return r.json()
