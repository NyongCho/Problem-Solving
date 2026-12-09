n, k = map(int, input().split())
road = input().strip()

idx = 1
can = [False] * (n+1)
can[0] = True

while idx < n:
    if road[idx] == '_':
        can[idx] = can[idx-1] or (idx >= k and can[idx-k])
    idx += 1

            
if can[idx-1]:
    print('YES')
else:
    print('NO')