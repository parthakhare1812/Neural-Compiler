"""
mutator.py

Advanced mutation engine.
"""

import random


class Mutator:

    # -----------------------------------------------------
    # BIT FLIP
    # -----------------------------------------------------

    @staticmethod
    def bit_flip(code):

        idx = random.randint(
            0,
            len(code) - 1
        )

        bit = 1 << random.randint(0, 7)

        code[idx] ^= bit

        return code

    # -----------------------------------------------------
    # BYTE REPLACE
    # -----------------------------------------------------

    @staticmethod
    def byte_replace(code):

        idx = random.randint(
            0,
            len(code) - 1
        )

        code[idx] = random.randint(0, 255)

        return code

    # -----------------------------------------------------
    # BYTE SWAP
    # -----------------------------------------------------

    @staticmethod
    def byte_swap(code):

        i = random.randint(0, len(code)-1)
        j = random.randint(0, len(code)-1)

        code[i], code[j] = code[j], code[i]

        return code

    # -----------------------------------------------------
    # SEGMENT DUPLICATION
    # -----------------------------------------------------

    @staticmethod
    def duplicate_segment(code):

        if len(code) < 4:
            return code

        start = random.randint(0, len(code)-3)

        segment = code[start:start+2]

        insert_pos = random.randint(
            0,
            len(code)-1
        )

        code[insert_pos:insert_pos] = segment

        return code[:64]

    # -----------------------------------------------------
    # FULL RANDOM MUTATION
    # -----------------------------------------------------

    @staticmethod
    def mutate(code):

        mutation = random.choice([
            Mutator.bit_flip,
            Mutator.byte_replace,
            Mutator.byte_swap,
            Mutator.duplicate_segment
        ])

        return mutation(code)