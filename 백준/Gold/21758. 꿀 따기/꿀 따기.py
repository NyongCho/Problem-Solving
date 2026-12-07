n = int(input())
honey = list(map(int, input().split()))
msum = [0] * n
msum[0] = honey[0]

for i in range(1, n):
    msum[i] = msum[i - 1] + honey[i]

max_honey = 0
fix1 = msum[n - 1] - msum[0]
fix2 = msum[n - 1] - honey[n-1]
for i in range(1, n-1):
    current1 = fix1 - honey[i] + (msum[n-1] - msum[i])
    current2 = fix2 - honey[n-1-i] + msum[n-2-i]
    max_honey = max(max_honey, current1, current2)

for i in range(0, n-2):
    current = (msum[n-2-i] - msum[0]) + (msum[n-2] - msum[n-3-i])
    max_honey = max(max_honey, current)

print(max_honey)