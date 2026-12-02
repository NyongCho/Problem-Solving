n = int(input())
arr = list(map(int, input().split()))

current_sum = max_sum = arr[0]

for rear in range(1, n):
    x = arr[rear]
    current_sum = max(x, current_sum + x)
    max_sum = max(max_sum, current_sum)

print(max_sum)