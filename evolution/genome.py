"""
genome.py

Stable genome representation.
"""

import random


VALID_OPCODES = [
    0x01,  # LOAD
    0x03,  # MOV
    0x10,  # ADD
    0x11,  # SUB
    0x14,  # INC
    0x15,  # DEC
    0x30,  # CMP
    0x40,  # JMP
    0x41,  # JZ
    0x42,  # JNZ
    0x50,  # PUSH
    0x51,  # POP
    0xFE,  # NOP
    0xFF,  # HALT
]


class Genome:

    def __init__(
        self,
        size=64,
        randomize=True
    ):

        self.size = size

        self.code = []

        if randomize:

            self.code = self.generate_valid_code()

        self.fitness = 0

        self.age = 0

        self.generation = 0

        self.execution_time = 0

        self.valid = True

    # ---------------------------------------------------
    # GENERATE SAFE CODE
    # ---------------------------------------------------

    def generate_valid_code(self):

        code = []

        for _ in range(self.size):

            code.append(
                random.choice(VALID_OPCODES)
            )

        # Ensure termination
        code[-1] = 0xFF

        return code

    # ---------------------------------------------------
    # MUTATE
    # ---------------------------------------------------

    def mutate(self, mutation_rate=0.05):

        for i in range(len(self.code)):

            if random.random() < mutation_rate:

                mutation_type = random.choice([
                    "replace",
                    "bit_flip",
                    "increment",
                    "decrement"
                ])

                # -------------------------------
                # REPLACE
                # -------------------------------

                if mutation_type == "replace":

                    self.code[i] = random.choice(
                        VALID_OPCODES
                    )

                # -------------------------------
                # BIT FLIP
                # -------------------------------

                elif mutation_type == "bit_flip":

                    self.code[i] ^= (
                        1 << random.randint(0, 7)
                    )

                    self.code[i] &= 0xFF

                # -------------------------------
                # INCREMENT
                # -------------------------------

                elif mutation_type == "increment":

                    self.code[i] = (
                        self.code[i] + 1
                    ) & 0xFF

                # -------------------------------
                # DECREMENT
                # -------------------------------

                elif mutation_type == "decrement":

                    self.code[i] = (
                        self.code[i] - 1
                    ) & 0xFF

        # Always ensure HALT exists
        self.code[-1] = 0xFF

    # ---------------------------------------------------
    # CLONE
    # ---------------------------------------------------

    def clone(self):

        child = Genome(
            size=self.size,
            randomize=False
        )

        child.code = self.code.copy()

        child.fitness = self.fitness

        child.age = self.age

        child.generation = self.generation

        child.execution_time = self.execution_time

        child.valid = self.valid

        return child

    # ---------------------------------------------------
    # STRING
    # ---------------------------------------------------

    def __repr__(self):

        return (
            f"<Genome "
            f"fitness={self.fitness} "
            f"valid={self.valid}>"
        )