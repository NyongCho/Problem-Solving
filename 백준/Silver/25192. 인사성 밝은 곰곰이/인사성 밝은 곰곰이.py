import sys
input = sys.stdin.readline

def insert(key, value):
    hk = key % prime
    if hash_table.get(hk) == None:
        hash_table[hk] = []
    for e in hash_table[hk]:
        if e == value:
            return  0

    hash_table[hk].append(value)

n = int(input())

hash_table = {}
prime = 100009
cnt = 0

for _ in range(n):
    log = input().strip()
    if log == 'ENTER':
        for k, v in hash_table.items():
            cnt += len(v)
        hash_table = {}
        continue

    insert(hash(log), log)

for k, v in hash_table.items():
    cnt += len(v)

print(cnt)