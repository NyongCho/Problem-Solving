n = int(input())

prime = 1500007
hash_map = {}

def insert(hash_key, key, value):
    hash_list = hash_map.get(hash_key)
    if hash_list == None:
        hash_map[hash_key] = []
    hash_map[hash_key].append((key, value))

def delete(hash_key, key):
    hash_list = hash_map.get(hash_key)
    if hash_list == None:
        return False

    for i, e in enumerate(hash_list):
        if e[0] == key:
            del hash_list[i]

            if not hash_list:
                del hash_map[hash_key]

            return True

    return False
                        

for _ in range(n):
    name, io = input().split()
    io = 1 if io == 'enter' else 0
    key = hash(name)
    hash_key = key % prime

    if io:
        insert(hash_key, key, name)
    else:
        delete(hash_key, key)


now = []

for k, vs in hash_map.items():
    for v in vs:
        now.append(v[1])

print(*sorted(now, reverse=True), sep='\n')