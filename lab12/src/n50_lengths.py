import sys

# 사용법: python3 src/n50_lengths.py 12 3 20 8 1 15 6


def n50(lengths):
    lengths = sorted(lengths, reverse=True)
    total = sum(lengths)
    half = total / 2

    running = 0
    for length in lengths:
        running = running + length
        print("  길이", length, "누적", running)
        if running >= half:
            return length


lengths = []
for arg in sys.argv[1:]:
    lengths.append(int(arg))

print("contig 길이:", lengths)
print("내림차순:", sorted(lengths, reverse=True))
print("전체 길이:", sum(lengths))
print("절반:", sum(lengths) / 2)
result = n50(lengths)
print("N50:", result)
