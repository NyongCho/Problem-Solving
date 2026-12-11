jang = list(map(int, input().split()))

n = int(input())
total = 0

for _ in range(n):
    j, p, c = input().strip().split()
    j = int(j)
    p = float(p)
    c = int(c)

    if p >= 2.0 and c >= 17:
        total += jang[j]

print(total)