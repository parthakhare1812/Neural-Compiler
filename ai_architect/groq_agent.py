"""
groq_agent.py

AI Architect module powered by Groq.
Used for:
- repairing corrupted assembly
- optimizing evolved programs
- suggesting opcode improvements
"""

import os
from groq import Groq


class GroqArchitect:

    def __init__(self):

        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError(
                "GROQ_API_KEY environment variable not found."
            )

        self.client = Groq(api_key=api_key)

        self.model = "llama3-70b-8192"

    # -----------------------------------------------------
    # GENERIC QUERY
    # -----------------------------------------------------

    def ask(self, prompt):

        try:

            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are a low-level compiler engineer "
                            "specialized in assembly optimization, "
                            "binary mutation repair, and CPU architecture."
                        )
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.3,
                max_tokens=2048
            )

            return response.choices[0].message.content

        except Exception as e:

            return f"[Groq Error] {str(e)}"

    # -----------------------------------------------------
    # REPAIR BROKEN ASSEMBLY
    # -----------------------------------------------------

    def repair_assembly(
        self,
        assembly_code,
        error_message=""
    ):

        prompt = f"""
You are repairing a corrupted assembly program.

GOALS:
1. Remove illegal opcodes
2. Prevent infinite loops
3. Reduce instruction count
4. Preserve original intent

ERROR:
{error_message}

ASSEMBLY:
{assembly_code}

Return ONLY corrected assembly code.
"""

        return self.ask(prompt)

    # -----------------------------------------------------
    # OPTIMIZE PROGRAM
    # -----------------------------------------------------

    def optimize_program(self, assembly_code):

        prompt = f"""
Optimize this assembly program.

OBJECTIVES:
- reduce clock cycles
- reduce memory accesses
- improve loop efficiency
- minimize instruction count

PROGRAM:
{assembly_code}

Return ONLY optimized assembly.
"""

        return self.ask(prompt)

    # -----------------------------------------------------
    # EXPLAIN PROGRAM
    # -----------------------------------------------------

    def explain_program(self, assembly_code):

        prompt = f"""
Explain this assembly program line-by-line.

PROGRAM:
{assembly_code}
"""

        return self.ask(prompt)