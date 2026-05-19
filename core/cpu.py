"""
cpu.py

Stable 8-bit CPU Emulator.
"""

from core.instruction_set import (
    INSTRUCTION_SET,
    REGISTER_MAP
)


class CPU:

    def __init__(self, memory):

        self.memory = memory

        self.registers = {
            "A": 0,
            "B": 0,
            "C": 0,
            "D": 0,
        }

        self.pc = 0

        self.sp = memory.size - 1

        self.flags = {
            "Z": 0,
            "N": 0,
        }

        self.running = True

        self.cycles = 0

    # -------------------------------------------------
    # FETCH
    # -------------------------------------------------

    def fetch(self):

        if self.pc >= self.memory.size:

            raise MemoryError(
                "Program counter exceeded memory."
            )

        byte = self.memory.read(self.pc)

        self.pc += 1

        return byte

    # -------------------------------------------------
    # FLAGS
    # -------------------------------------------------

    def update_flags(self, value):

        self.flags["Z"] = int(value == 0)

        self.flags["N"] = int(value < 0)

    # -------------------------------------------------
    # STACK
    # -------------------------------------------------

    def push(self, value):

        if self.sp <= 0:

            raise OverflowError(
                "Stack overflow"
            )

        self.memory.write(
            self.sp,
            value
        )

        self.sp -= 1

    def pop(self):

        if self.sp >= self.memory.size - 1:

            raise OverflowError(
                "Stack underflow"
            )

        self.sp += 1

        return self.memory.read(self.sp)

    # -------------------------------------------------
    # EXECUTE
    # -------------------------------------------------

    def execute(self, opcode):

        if opcode not in INSTRUCTION_SET:

            # Invalid opcode becomes NOP
            self.cycles += 1
            return

        instr = INSTRUCTION_SET[opcode]

        try:

            # -------------------------------------
            # LOAD
            # -------------------------------------

            if instr.name == "LOAD":

                reg = REGISTER_MAP.get(
                    self.fetch(),
                    "A"
                )

                value = self.fetch()

                self.registers[reg] = value

                self.update_flags(value)

            # -------------------------------------
            # MOV
            # -------------------------------------

            elif instr.name == "MOV":

                r1 = REGISTER_MAP.get(
                    self.fetch(),
                    "A"
                )

                r2 = REGISTER_MAP.get(
                    self.fetch(),
                    "A"
                )

                self.registers[r1] = (
                    self.registers[r2]
                )

            # -------------------------------------
            # ADD
            # -------------------------------------

            elif instr.name == "ADD":

                r1 = REGISTER_MAP.get(
                    self.fetch(),
                    "A"
                )

                r2 = REGISTER_MAP.get(
                    self.fetch(),
                    "A"
                )

                result = (
                    self.registers[r1]
                    + self.registers[r2]
                ) & 0xFF

                self.registers[r1] = result

                self.update_flags(result)

            # -------------------------------------
            # SUB
            # -------------------------------------

            elif instr.name == "SUB":

                r1 = REGISTER_MAP.get(
                    self.fetch(),
                    "A"
                )

                r2 = REGISTER_MAP.get(
                    self.fetch(),
                    "A"
                )

                result = (
                    self.registers[r1]
                    - self.registers[r2]
                ) & 0xFF

                self.registers[r1] = result

                self.update_flags(result)

            # -------------------------------------
            # INC
            # -------------------------------------

            elif instr.name == "INC":

                r = REGISTER_MAP.get(
                    self.fetch(),
                    "A"
                )

                self.registers[r] = (
                    self.registers[r] + 1
                ) & 0xFF

                self.update_flags(
                    self.registers[r]
                )

            # -------------------------------------
            # DEC
            # -------------------------------------

            elif instr.name == "DEC":

                r = REGISTER_MAP.get(
                    self.fetch(),
                    "A"
                )

                self.registers[r] = (
                    self.registers[r] - 1
                ) & 0xFF

                self.update_flags(
                    self.registers[r]
                )

            # -------------------------------------
            # CMP
            # -------------------------------------

            elif instr.name == "CMP":

                r1 = REGISTER_MAP.get(
                    self.fetch(),
                    "A"
                )

                r2 = REGISTER_MAP.get(
                    self.fetch(),
                    "A"
                )

                result = (
                    self.registers[r1]
                    - self.registers[r2]
                )

                self.update_flags(result)

            # -------------------------------------
            # JMP
            # -------------------------------------

            elif instr.name == "JMP":

                addr = self.fetch()

                if 0 <= addr < self.memory.size:
                    self.pc = addr

            # -------------------------------------
            # JZ
            # -------------------------------------

            elif instr.name == "JZ":

                addr = self.fetch()

                if (
                    self.flags["Z"]
                    and
                    0 <= addr < self.memory.size
                ):
                    self.pc = addr

            # -------------------------------------
            # JNZ
            # -------------------------------------

            elif instr.name == "JNZ":

                addr = self.fetch()

                if (
                    not self.flags["Z"]
                    and
                    0 <= addr < self.memory.size
                ):
                    self.pc = addr

            # -------------------------------------
            # PUSH
            # -------------------------------------

            elif instr.name == "PUSH":

                reg = REGISTER_MAP.get(
                    self.fetch(),
                    "A"
                )

                self.push(
                    self.registers[reg]
                )

            # -------------------------------------
            # POP
            # -------------------------------------

            elif instr.name == "POP":

                reg = REGISTER_MAP.get(
                    self.fetch(),
                    "A"
                )

                self.registers[reg] = self.pop()

            # -------------------------------------
            # HALT
            # -------------------------------------

            elif instr.name == "HALT":

                self.running = False

        except Exception:

            # Ignore bad instruction execution
            pass

        self.cycles += instr.cycles

    # -------------------------------------------------
    # RUN
    # -------------------------------------------------

    def run(self, max_cycles=2000):

        while (
            self.running
            and self.pc < self.memory.size
        ):

            if self.cycles >= max_cycles:

                break

            opcode = self.fetch()

            self.execute(opcode)