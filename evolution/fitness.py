"""
fitness.py

Fitness evaluation system.
"""

import time

from core.vm import VirtualMachine


TARGET_OUTPUT = 55


class FitnessEvaluator:

    def __init__(self):

        self.max_cycles = 2000

    # ---------------------------------------------------
    # EVALUATE
    # ---------------------------------------------------

    def evaluate(self, genome):

        vm = VirtualMachine()

        start = time.perf_counter()

        try:

            vm.load_program(genome.code)

            vm.execute(
                max_cycles=self.max_cycles
            )

            end = time.perf_counter()

            runtime = (
                end - start
            ) * 1000

            genome.execution_time = runtime

            output = vm.cpu.registers["A"]

            score = 0

            # ----------------------------------------
            # CORRECTNESS
            # ----------------------------------------

            if output == TARGET_OUTPUT:

                score += 10000

            else:

                score -= abs(
                    TARGET_OUTPUT - output
                ) * 10

            # ----------------------------------------
            # SPEED
            # ----------------------------------------

            score -= vm.cpu.cycles

            # ----------------------------------------
            # SIZE EFFICIENCY
            # ----------------------------------------

            score -= len(genome.code) * 0.5

            genome.fitness = score

            genome.valid = True

        except Exception:

            genome.fitness = -5000

            genome.valid = False

        return genome.fitness