import sys, argparse

NATO = {
    "A": "Alpha", "B": "Bravo", "C": "Charlie", "D": "Delta", "E": "Echo",
    "F": "Foxtrot", "G": "Golf", "H": "Hotel", "I": "India", "J": "Juliet",
    "K": "Kilo", "L": "Lima", "M": "Mike", "N": "November", "O": "Oscar",
    "P": "Papa", "Q": "Quebec", "R": "Romeo", "S": "Sierra", "T": "Tango",
    "U": "Uniform", "V": "Victor", "W": "Whiskey", "X": "X-ray", "Y": "Yankee",
    "Z": "Zulu", "0": "Zero", "1": "One", "2": "Two", "3": "Three",
    "4": "Four", "5": "Five", "6": "Six", "7": "Seven", "8": "Eight", "9": "Niner",
}
REVERSE = {v.upper(): k for k, v in NATO.items()}

def encode(text):
    return " ".join(NATO.get(c.upper(), c) for c in text if c != " ")

def decode(text):
    return "".join(REVERSE.get(w.upper(), w) for w in text.split())

def main():
    p = argparse.ArgumentParser(description="NATO phonetic alphabet")
    p.add_argument("action", choices=["encode", "decode"])
    p.add_argument("text", nargs="?")
    args = p.parse_args()
    text = args.text or sys.stdin.read().strip()
    print(encode(text) if args.action == "encode" else decode(text))

if __name__ == "__main__":
    main()
