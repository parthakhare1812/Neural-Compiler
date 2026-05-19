"""
profiler.py

Performance profiler for evolved programs.
"""

import time


class ExecutionProfiler:

    def __init__(self):

        self.start_time = None
        self.end_time = None

    def start(self):

        self.start_time = time.perf_counter()

    def stop(self):

        self.end_time = time.perf_counter()

    def elapsed(self):

        return (
            self.end_time - self.start_time
        ) * 1000

    def report(self):

        return {
            "execution_time_ms": round(
                self.elapsed(),
                5
            )
        }