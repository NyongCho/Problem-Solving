m = [[0 for _ in range(101)] for _ in range(101)]

def attach(a, b):
    global m
    for i in range(a, a+10):
        for j in range(b, b+10):
            m[i][j] = 1

n = int(input())

for _ in range(n):
    a, b = map(int, input().split())
    attach(a, b)

ans = 0
for i in range(101):
    for j in range(101):
        if m[i][j] == 1:
            ans += 1

print(ans)