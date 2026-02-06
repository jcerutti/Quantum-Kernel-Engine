class GateMapper:
    def __init__(self, backend):
        self.backend = backend

    def map_gate(self, gate):
        if self.backend == "ibm":
            return self._ibm_map(gate)
        if self.backend == "rigetti":
            return self._rigetti_map(gate)
        if self.backend == "ionq":
            return self._ionq_map(gate)
        return gate

    def _ibm_map(self, gate):
        table = {
            "H": "h",
            "CX": "cx",
            "X": "x"
        }
        return table.get(gate, gate)

    def _rigetti_map(self, gate):
        table = {
            "H": "H",
            "CX": "CNOT"
        }
        return table.get(gate, gate)

    def _ionq_map(self, gate):
        table = {
            "H": "RX+RZ",
            "CX": "MS"
        }
        return table.get(gate, gate)
