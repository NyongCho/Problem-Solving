n, x = map(int,input().strip().split())

days = list(map(int, input().strip().split()))
minimum_sum = days[0]+days[1]
current_sum = minimum_sum

for i in range(2, n):
    current_sum += days[i]
    current_sum -= days[i-2]

    minimum_sum = min(minimum_sum, current_sum)

print(minimum_sum*x)