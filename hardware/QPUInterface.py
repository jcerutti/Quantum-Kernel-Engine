from abc import ABC, abstractmethod

class QPUInterface(ABC):

    @abstractmethod
    def create_circuit(self, qubits, cbits):
        pass

    @abstractmethod
    def apply_gate(self, gate, targets):
        pass

    @abstractmethod
    def measure_all(self):
        pass

    @abstractmethod
    def run(self):
        pass
