n, x = map(int,input().strip().split())
best = -1
min_diff = x

for _ in range(n):
    a, b = map(int,input().split())
    c = a+b

    diff = x - c
    if diff < 0:
        continue

    if diff < min_diff:
        min_diff = diff
        best = a


print(best)