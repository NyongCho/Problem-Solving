N = int(input())
S = input().strip()

dp = [0] * N
dp[0] = 1
prev = int(S[0])

for i, n in enumerate(S[1:]):
    x = int(n)
    if 1 <= prev and prev <= 9:
        dp[i+1] = dp[i]
        prev *= 10
        prev += x
    elif (10 <= prev and prev <= 63) or (x <= 1 and prev == 64):
        dp[i+1] = dp[i]
        prev *= 10
        prev += x
    elif x == 0 and prev >= 64:
        dp[i+1] = dp[i]+1
        if prev % 10 == 0:
            prev %100
            prev *= 10
            prev += x
        else:
            prev %= 10
            prev *= 10
            prev += x
    elif 64 <= prev:
        dp[i+1] = dp[i]+1
        prev = x

print(dp[N-1])