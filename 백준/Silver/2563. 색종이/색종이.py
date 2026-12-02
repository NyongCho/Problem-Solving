m = [0 for _ in range(100)]


n = int(input())

for _ in range(n):
    a, b = map(int, input().split())
    mask = 0b1111111111 << a
    for r in range(b, b + 10):
        m[r] |= mask

print(sum(r.bit_count() for r in m))