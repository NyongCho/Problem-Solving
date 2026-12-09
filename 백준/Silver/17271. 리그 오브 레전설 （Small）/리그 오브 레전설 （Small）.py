N, B = map(int, input().split())

dp = [1] * (N+1)

for i in range(B, N+1):
    dp[i] = (dp[i-1] + dp[i-B]) % 1000000007

print(dp[N])