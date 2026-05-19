"""
memory.py

Handles RAM operations for the virtual machine.
"""

class Memory:

    def __init__(self, size=256):
        self.size = size
        self.data = [0] * size

    def validate_address(self, address):

        if not 0 <= address < self.size:
            raise MemoryError(
                f"Invalid memory access at {address}"
            )

    def read(self, address):

        self.validate_address(address)

        return self.data[address]

    def write(self, address, value):

        self.validate_address(address)

        self.data[address] = value & 0xFF

    def load_program(self, program):

        if len(program) > self.size:
            raise MemoryError(
                "Program exceeds memory size."
            )

        for i, byte in enumerate(program):
            self.write(i, byte)

    def dump(self, start=0, end=64):

        return self.data[start:end]

    def reset(self):

        self.data = [0] * self.size