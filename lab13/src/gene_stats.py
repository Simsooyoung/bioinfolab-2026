import sys
from parse_gff import read_gff

features = read_gff(sys.argv[1])

# type이 CDS인 주석만 골라낸다
cds_list = []
for f in features:
    if f["type"] == "CDS":
        f["length"] = f["end"] - f["start"] + 1
        cds_list.append(f)

# 개수, 평균, 최소, 최대 길이
lengths = [f["length"] for f in cds_list]
print("CDS 개수:", len(lengths))
print("평균 길이:", round(sum(lengths) / len(lengths), 1))
print("평균 아미노산 개수(평균 길이/3):", round(sum(lengths) / len(lengths) / 3, 1))
print("최소 길이:", min(lengths))
print("최대 길이:", max(lengths))

# 정방향(+)과 역방향(-) 개수
plus = 0
minus = 0
for f in cds_list:
    if f["strand"] == "+":
        plus = plus + 1
    elif f["strand"] == "-":
        minus = minus + 1
print("정방향(+):", plus)
print("역방향(-):", minus)

# 가장 긴 CDS 다섯 개
print()
print("가장 긴 CDS 5개")
longest = sorted(cds_list, key=lambda f: f["length"], reverse=True)[:5]
for f in longest:
    print(f["seqid"], f["start"], f["end"], f["strand"], f["length"], f["attributes"], sep="\t")
