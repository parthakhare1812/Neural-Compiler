"""
helpers.py

General helper utilities.
"""

import random


def random_byte():

    return random.randint(0, 255)


def clamp(value, minimum, maximum):

    return max(
        minimum,
        min(value, maximum)
    )


def chunk_array(arr, chunk_size):

    return [
        arr[i:i+chunk_size]
        for i in range(0, len(arr), chunk_size)
    ]


def bytes_to_hex(byte_array):

    return " ".join(
        f"{b:02X}"
        for b in byte_array
    )