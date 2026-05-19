"""
vm.py

High-level VM wrapper.
"""

from core.memory import Memory
from core.cpu import CPU


class VirtualMachine:

    def __init__(self, memory_size=256):

        self.memory = Memory(memory_size)

        self.cpu = CPU(self.memory)

    def load_program(self, program):

        self.memory.load_program(program)

    def execute(self, max_cycles=5000):

        self.cpu.run(max_cycles)

    def reset(self):

        self.memory.reset()

        self.cpu = CPU(self.memory)

    def get_state(self):

        return {
            "registers": self.cpu.registers,
            "pc": self.cpu.pc,
            "sp": self.cpu.sp,
            "flags": self.cpu.flags,
            "cycles": self.cpu.cycles,
            "memory": self.memory.dump()
        }