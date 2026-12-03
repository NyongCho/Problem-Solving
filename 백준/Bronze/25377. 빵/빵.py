n = int(input())

ans = -1
m = 1001

for _ in range(n):
    a, b = map(int, input().split())
    if a <= b and b < m:
        m = b
        ans = m

print(ans)