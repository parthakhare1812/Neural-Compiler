"""
repair_engine.py

Self-healing repair engine for evolved programs.
"""

from ai_architect.groq_agent import GroqArchitect


class RepairEngine:

    def __init__(self):

        self.architect = GroqArchitect()

    # ----------------------------------------------------
    # REPAIR EXECUTION FAILURES
    # ----------------------------------------------------

    def repair(
        self,
        assembly_code,
        exception_message
    ):

        repaired = self.architect.repair_assembly(
            assembly_code=assembly_code,
            error_message=exception_message
        )

        return repaired

    # ----------------------------------------------------
    # LOOP DETECTION REPAIR
    # ----------------------------------------------------

    def repair_infinite_loop(self, assembly_code):

        prompt = f"""
This assembly program causes an infinite loop.

Fix the logic while preserving behavior.

PROGRAM:
{assembly_code}
"""

        repaired = self.architect.ask(prompt)

        return repaired

    # ----------------------------------------------------
    # INVALID OPCODE REPAIR
    # ----------------------------------------------------

    def repair_illegal_opcode(self, assembly_code):

        prompt = f"""
This assembly contains illegal opcodes.

Replace invalid instructions with valid ones.

PROGRAM:
{assembly_code}
"""

        repaired = self.architect.ask(prompt)

        return repaired

    # ----------------------------------------------------
    # OPTIMIZATION REPAIR
    # ----------------------------------------------------

    def optimize(self, assembly_code):

        return self.architect.optimize_program(
            assembly_code
        )