from abc import ABC, abstractmethod

class AbstractQPU(ABC):

    @abstractmethod
    def allocate(self, qubits: int, cbits: int):
        pass

    @abstractmethod
    def apply_gate(self, name: str, targets: list):
        pass

    @abstractmethod
    def measure(self):
        pass

    @abstractmethod
    def run(self):
        pass
