class BaseQPU:
    def is_hardware(self):
        return False

    def supports_gate(self, gate):
        return True
