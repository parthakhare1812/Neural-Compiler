"""
assembler.py

Custom assembler for Neural Compiler VM.

Converts assembly language into raw machine code.
"""

from core.instruction_set import (
    NAME_TO_OPCODE,
    REGISTER_MAP
)


REGISTER_LOOKUP = {
    "A": 0x00,
    "B": 0x01,
    "C": 0x02,
    "D": 0x03,
}


class Assembler:

    def __init__(self):

        self.labels = {}

    # -------------------------------------------------------
    # CLEAN SOURCE
    # -------------------------------------------------------

    def preprocess(self, source):

        lines = []

        for line in source.split("\n"):

            line = line.strip()

            if not line:
                continue

            if line.startswith(";"):
                continue

            lines.append(line)

        return lines

    # -------------------------------------------------------
    # PASS 1 LABEL SCAN
    # -------------------------------------------------------

    def scan_labels(self, lines):

        address = 0

        for line in lines:

            if line.endswith(":"):

                label = line[:-1]

                self.labels[label] = address

                continue

            parts = line.split()

            instr = parts[0].upper()

            opcode = NAME_TO_OPCODE.get(instr)

            if opcode is None:
                raise Exception(
                    f"Unknown instruction: {instr}"
                )

            from core.instruction_set import INSTRUCTION_SET

            address += 1 + INSTRUCTION_SET[opcode].operands

    # -------------------------------------------------------
    # ASSEMBLE
    # -------------------------------------------------------

    def assemble(self, source):

        lines = self.preprocess(source)

        self.scan_labels(lines)

        machine_code = []

        for line in lines:

            if line.endswith(":"):
                continue

            parts = line.split()

            instr_name = parts[0].upper()

            opcode = NAME_TO_OPCODE.get(instr_name)

            if opcode is None:
                raise Exception(
                    f"Unknown instruction: {instr_name}"
                )

            machine_code.append(opcode)

            operands = parts[1:]

            for operand in operands:

                operand = operand.replace(",", "")

                # REGISTER
                if operand in REGISTER_LOOKUP:

                    machine_code.append(
                        REGISTER_LOOKUP[operand]
                    )

                # LABEL
                elif operand in self.labels:

                    machine_code.append(
                        self.labels[operand]
                    )

                # NUMBER
                else:

                    value = int(operand)

                    machine_code.append(
                        value & 0xFF
                    )

        return machine_code

    # -------------------------------------------------------
    # DISASSEMBLER
    # -------------------------------------------------------

    def disassemble(self, bytecode):

        from core.instruction_set import (
            INSTRUCTION_SET,
            REGISTER_MAP
        )

        reverse_registers = {
            v: k for k, v in REGISTER_MAP.items()
        }

        i = 0

        lines = []

        while i < len(bytecode):

            opcode = bytecode[i]

            i += 1

            if opcode not in INSTRUCTION_SET:

                lines.append(
                    f"DB {hex(opcode)}"
                )

                continue

            instr = INSTRUCTION_SET[opcode]

            operands = []

            for _ in range(instr.operands):

                val = bytecode[i]
                i += 1

                if val in reverse_registers:

                    operands.append(
                        reverse_registers[val]
                    )

                else:

                    operands.append(str(val))

            line = (
                instr.name
                + " "
                + " ".join(operands)
            )

            lines.append(line.strip())

        return "\n".join(lines)