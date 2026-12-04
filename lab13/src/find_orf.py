import sys
from fasta import reverse_complement
 
STOPS = ["TAA", "TAG", "TGA"]
 
def find_orfs(seq, frame):
    orfs = []
    start = None
 
    for i in range(frame, len(seq) - 2, 3):
        codon = seq[i:i + 3]
 
        if codon == "ATG" and start is None:
            start = i
        elif codon in STOPS and start is not None:
            orfs.append((start, i + 3))
            start = None
 
    return orfs
 
seq = sys.argv[1].upper()
rc = reverse_complement(seq)

# + 가닥: 입력 서열, - 가닥: 역상보 서열
for strand, s in [("+", seq), ("-", rc)]:
    for frame in [0, 1, 2]:
        orfs = find_orfs(s, frame)
        print(strand, "가닥 틀", frame + 1, ":", orfs)
        for start, end in orfs:
            print("   ", s[start:end], "길이", end - start)
