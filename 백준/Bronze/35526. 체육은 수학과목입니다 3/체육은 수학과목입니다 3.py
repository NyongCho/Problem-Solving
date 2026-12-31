d, m, v = map(int, input().strip().split())

left_time = 60-m

if d < v*left_time:
    print("run")
else:
    print("late")