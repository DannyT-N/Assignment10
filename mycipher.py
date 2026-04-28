import sys

def main():
    shift = int(sys.argv[1])
    for line in sys.stdin:
        text = ''.join(c for c in line.upper() if c.isalpha())
        encoded = ''.join(chr((ord(c) - 65 + shift) % 26 + 65) for c in text)
        blocks = [encoded[i:i+5] for i in range(0, len(encoded), 5)]
        lines = [' '.join(blocks[i:i+10]) for i in range(0, len(blocks), 10)]
        print('\n'.join(lines))

main()
