# 길이 L인 서열에서 k-mer 개수 구하기
# 사용법: python3 src/count_kmers.py


def count_kmers(L, k):
    # k가 1보다 작거나 L보다 크면 만들 수 있는 k-mer가 없다
    if k < 1 or k > L:
        return 0
    return L - k + 1


def count_by_hand(L, k):
    # 공식 없이 길이 L인 서열을 만들고 한 칸씩 밀면서 직접 센다
    seq = "A" * L
    count = 0
    i = 0
    while i + k <= len(seq):
        kmer = seq[i:i + k]
        if len(kmer) == k:
            count = count + 1
        i = i + 1
    return count


tests = [
    (10, 5),   # 일반적인 경우
    (10, 1),   # k = 1 -> 염기 개수와 같다
    (10, 10),  # k = L -> 서열 전체 1개
    (10, 11),  # k > L -> 0개
    (5, 20),   # k가 L보다 훨씬 큼
    (0, 3),    # 빈 서열
    (100, 21), # 실제 분석에서 자주 쓰는 k
    (1000, 31),
]

all_ok = True
print("L\tk\t함수\t직접\t일치")
for L, k in tests:
    a = count_kmers(L, k)
    b = count_by_hand(L, k)
    ok = (a == b)
    if not ok:
        all_ok = False
    print(str(L) + "\t" + str(k) + "\t" + str(a) + "\t" + str(b) + "\t" + str(ok))

print()
print("모든 경우 일치:", all_ok)
print("참고: k > L 일 때 공식 L - k + 1 을 그대로 쓰면 (L=5, k=20) ->", 5 - 20 + 1, "처럼 음수가 나온다")
