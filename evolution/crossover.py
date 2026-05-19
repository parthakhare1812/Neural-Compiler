"""
crossover.py

Genetic crossover operators.
"""

import random

from evolution.genome import Genome


class Crossover:

    # ---------------------------------------------------
    # SINGLE POINT
    # ---------------------------------------------------

    @staticmethod
    def single_point(parent1, parent2):

        point = random.randint(
            1,
            len(parent1.code)-1
        )

        child_code = (
            parent1.code[:point]
            + parent2.code[point:]
        )

        child = Genome(
            size=len(child_code),
            randomize=False
        )

        child.code = child_code

        return child

    # ---------------------------------------------------
    # TWO POINT
    # ---------------------------------------------------

    @staticmethod
    def two_point(parent1, parent2):

        size = len(parent1.code)

        p1 = random.randint(0, size//2)

        p2 = random.randint(
            p1,
            size-1
        )

        child_code = (
            parent1.code[:p1]
            + parent2.code[p1:p2]
            + parent1.code[p2:]
        )

        child = Genome(
            size=size,
            randomize=False
        )

        child.code = child_code

        return child

    # ---------------------------------------------------
    # UNIFORM CROSSOVER
    # ---------------------------------------------------

    @staticmethod
    def uniform(parent1, parent2):

        child_code = []

        for b1, b2 in zip(
            parent1.code,
            parent2.code
        ):

            chosen = random.choice([b1, b2])

            child_code.append(chosen)

        child = Genome(
            size=len(child_code),
            randomize=False
        )

        child.code = child_code

        return child