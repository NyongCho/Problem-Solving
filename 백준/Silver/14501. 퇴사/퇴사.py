n = int(input())
dp = [0] * (n+2)

tasks = []
for _ in range(n):
    tasks.append(list(map(int, input().split())))

for i, task in enumerate(tasks[::-1]):
    t, p = task
    end = n-i +t-1
    if end > n:
        dp[n-i] = dp[n-i+1]
        continue
    dp[n-i] = max(dp[n-i+1], dp[end+1] + p)
print(dp[1])