class IBMPulseBackend(PulseBackend):
    def play(self, pulse, qubit):
        print(f"[IBM Pulse] {pulse} on q{qubit}")
