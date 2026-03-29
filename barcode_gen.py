import argparse

CODE128_B = {chr(i+32): i for i in range(95)}
CODE128_B["START"] = 104
CODE128_B["STOP"] = 106

PATTERNS = {
    0: "11011001100", 1: "11001101100", 2: "11001100110", 3: "10010011000",
    4: "10010001100", 5: "10001001100", 6: "10011001000", 7: "10011000100",
    8: "10001100100", 9: "11001001000", 10: "11001000100", 11: "11000100100",
}

def encode(text):
    values = [CODE128_B["START"]]
    for c in text:
        if c in CODE128_B: values.append(CODE128_B[c])
    checksum = values[0]
    for i, v in enumerate(values[1:], 1):
        checksum += i * v
    checksum %= 103
    values.append(checksum)
    values.append(CODE128_B["STOP"])
    return values

def display(text, height=8):
    values = encode(text)
    bar = ""
    for v in values:
        if v in PATTERNS: bar += PATTERNS[v]
        else: bar += "10" * 6
    for _ in range(height):
        print("".join("█" if c == "1" else " " for c in bar))
    print(f"  {text}")

def main():
    p = argparse.ArgumentParser(description="Barcode generator")
    p.add_argument("text")
    p.add_argument("-H", "--height", type=int, default=6)
    args = p.parse_args()
    display(args.text, args.height)

if __name__ == "__main__":
    main()
