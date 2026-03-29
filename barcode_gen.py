#!/usr/bin/env python3
"""Barcode Generator - Generate Code 128 barcodes as ASCII."""
import sys

CODE128B = {" ": "11011001100", "!": "11001101100", '"': "11001100110", "#": "10010011000",
    "0": "10110011100", "1": "10001101100", "2": "10001100110", "3": "11010010000",
    "4": "11010000100", "5": "11000010100", "6": "10110001000", "7": "10001011000",
    "8": "10001000110", "9": "11101001100", "A": "11101000100", "B": "11100010100",
    "C": "11100010010", "D": "11011100100", "E": "11001110100", "F": "11001110010",
    "G": "11100110100", "H": "11100110010", "I": "11100100110", "J": "11101100100",
    "K": "11100110100", "L": "11101100010", "M": "11101100010", "N": "11001001000",
    "O": "10010110000", "P": "11001000010", "Q": "11000100010", "R": "10110010000",
    "S": "10010010000", "T": "10001001000", "U": "11001001000", "V": "10110000100",
    "W": "10010000100", "X": "10001000010", "Y": "11000010010", "Z": "11000000110"}

START_B = "11010010000"
STOP = "1100011101011"

def encode(text):
    bars = START_B
    for ch in text.upper():
        bars += CODE128B.get(ch, "10000100010")
    bars += STOP
    return bars

def render(bars, height=10):
    lines = []
    for _ in range(height):
        lines.append("".join("█" if b == "1" else " " for b in bars))
    return "\n".join(lines)

def main():
    text = sys.argv[1] if len(sys.argv) > 1 else "HELLO 123"
    bars = encode(text)
    print(f"=== Barcode (Code 128) ===\nText: {text}\n")
    print(render(bars))
    print(f"\n{''.join(' ' + c + ' ' for c in text):^{len(bars)}}")

if __name__ == "__main__":
    main()
