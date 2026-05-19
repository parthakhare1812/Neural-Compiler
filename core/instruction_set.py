"""
instruction_set.py

Defines the complete instruction set architecture (ISA)
for the Neural Compiler virtual CPU.
"""

from dataclasses import dataclass


@dataclass
class Instruction:
    opcode: int
    name: str
    operands: int
    cycles: int
    description: str


INSTRUCTION_SET = {

    # -----------------------------
    # DATA MOVEMENT
    # -----------------------------

    0x01: Instruction(
        0x01,
        "LOAD",
        2,
        2,
        "LOAD reg value"
    ),

    0x02: Instruction(
        0x02,
        "STORE",
        2,
        3,
        "STORE reg addr"
    ),

    0x03: Instruction(
        0x03,
        "MOV",
        2,
        1,
        "MOV reg1 reg2"
    ),

    # -----------------------------
    # ARITHMETIC
    # -----------------------------

    0x10: Instruction(
        0x10,
        "ADD",
        2,
        1,
        "ADD reg1 reg2"
    ),

    0x11: Instruction(
        0x11,
        "SUB",
        2,
        1,
        "SUB reg1 reg2"
    ),

    0x12: Instruction(
        0x12,
        "MUL",
        2,
        3,
        "MUL reg1 reg2"
    ),

    0x13: Instruction(
        0x13,
        "DIV",
        2,
        4,
        "DIV reg1 reg2"
    ),

    0x14: Instruction(
        0x14,
        "INC",
        1,
        1,
        "INC reg"
    ),

    0x15: Instruction(
        0x15,
        "DEC",
        1,
        1,
        "DEC reg"
    ),

    # -----------------------------
    # LOGICAL
    # -----------------------------

    0x20: Instruction(
        0x20,
        "AND",
        2,
        1,
        "AND reg1 reg2"
    ),

    0x21: Instruction(
        0x21,
        "OR",
        2,
        1,
        "OR reg1 reg2"
    ),

    0x22: Instruction(
        0x22,
        "XOR",
        2,
        1,
        "XOR reg1 reg2"
    ),

    0x23: Instruction(
        0x23,
        "NOT",
        1,
        1,
        "NOT reg"
    ),

    # -----------------------------
    # COMPARISON
    # -----------------------------

    0x30: Instruction(
        0x30,
        "CMP",
        2,
        1,
        "CMP reg1 reg2"
    ),

    # -----------------------------
    # CONTROL FLOW
    # -----------------------------

    0x40: Instruction(
        0x40,
        "JMP",
        1,
        2,
        "JMP addr"
    ),

    0x41: Instruction(
        0x41,
        "JZ",
        1,
        2,
        "JZ addr"
    ),

    0x42: Instruction(
        0x42,
        "JNZ",
        1,
        2,
        "JNZ addr"
    ),

    0x43: Instruction(
        0x43,
        "CALL",
        1,
        4,
        "CALL addr"
    ),

    0x44: Instruction(
        0x44,
        "RET",
        0,
        4,
        "RET"
    ),

    # -----------------------------
    # STACK
    # -----------------------------

    0x50: Instruction(
        0x50,
        "PUSH",
        1,
        2,
        "PUSH reg"
    ),

    0x51: Instruction(
        0x51,
        "POP",
        1,
        2,
        "POP reg"
    ),

    # -----------------------------
    # SYSTEM
    # -----------------------------

    0xFE: Instruction(
        0xFE,
        "NOP",
        0,
        1,
        "NOP"
    ),

    0xFF: Instruction(
        0xFF,
        "HALT",
        0,
        1,
        "HALT"
    ),
}


REGISTER_MAP = {
    0x00: "A",
    0x01: "B",
    0x02: "C",
    0x03: "D",
}


NAME_TO_OPCODE = {
    instr.name: opcode
    for opcode, instr in INSTRUCTION_SET.items()
}