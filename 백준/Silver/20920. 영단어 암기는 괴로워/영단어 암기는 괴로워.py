import sys
input = sys.stdin.readline

N, M = map(int, input().split())

hash_map = {}
p = 150001

for _ in range(N):
    word = input().strip()
    key = hash(word)
    hk = key % p
    length = len(word)
    if length < M:
        continue

    if hash_map.get(hk) == None:
        hash_map[hk] = []
        hash_map[hk].append([1, length, word, key])
        continue

    f = 0
    for i, e in enumerate(hash_map[hk]):
        if key == e[-1]:
            hash_map[hk][i][0] += 1
            f = 1
            break

    if f == 0:
        hash_map[hk].append([1, length, word, key])

ans = []

for k, v in hash_map.items():
    for e in v:
        ans.append(e[:3])

ans = sorted(ans, key=lambda x: (-x[0], -x[1], x[2]))

for x in ans:
    print(x[-1])