N = int(input())

brightness = list(map(int, input().split()))
onoff = list(map(int, input().split()))

base_sum = sum([brightness[i] if onoff[i] == 1 else 0 for i, e in enumerate(onoff)])
c = [-1*brightness[i] if onoff[i] == 1 else brightness[i] for i, e in enumerate(onoff)]

current_max = global_max= c[0]

for i in range(1, N):
    current_max = max(c[i], current_max + c[i])
    global_max = max(global_max, current_max)

ans = base_sum + global_max
print(ans)