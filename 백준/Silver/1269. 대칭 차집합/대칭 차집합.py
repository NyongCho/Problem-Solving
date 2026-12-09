def insert(key, value):
    hk = key % prime
    if hash_table.get(hk) == None:
        hash_table[hk] = []

    hash_table[hk].append(value)

def delete(key, value):
    hk = key % prime
    if hash_table.get(hk) == None:
        return False
    for x in hash_table[hk]:
        if x == value:
            hash_table[hk].remove(value)

            if hash_table[hk] == []:
                del hash_table[hk]
            return True


    return False

a, b = map(int, input().split())

hash_table = {}
prime = 300007

alist = list(map(int, input().split()))
blist = list(map(int, input().split()))

for e in alist:
    insert(hash(e), e)

for e in blist:
    key = hash(e)
    
    if delete(key, e):
        continue

    insert(key, e)

cnt = 0
for k, v in hash_table.items():
    cnt += len(v)

print(cnt)
