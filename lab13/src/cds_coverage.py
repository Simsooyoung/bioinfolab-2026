import sys
from parse_gff import read_gff
from fasta import read_fasta

# 사용법: python3 src/cds_coverage.py doc/prokka_out/sample.gff doc/prokka_out/sample.fna
features = read_gff(sys.argv[1])
seqs = read_fasta(sys.argv[2])

# 1. 모든 CDS의 길이를 합한다
cds_total = 0
cds_count = 0
for f in features:
    if f["type"] == "CDS":
        cds_total = cds_total + (f["end"] - f["start"] + 1)
        cds_count = cds_count + 1

# 유전체 전체 크기 = 모든 contig 길이의 합
genome_size = 0
for name in seqs:
    genome_size = genome_size + len(seqs[name])

# 2. CDS 길이 총합이 유전체에서 차지하는 비율(%)
percent = cds_total / genome_size * 100

print("CDS 개수:", cds_count)
print("CDS 길이 총합:", cds_total)
print("유전체 전체 크기:", genome_size)
print("CDS 비율(%):", round(percent, 2))
