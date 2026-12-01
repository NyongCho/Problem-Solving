x = []
for _ in range(2):
    a, b = map(int, input().split(':'))
    x.append(a * 60 + b)

if x[0] > x[1]:
    print("NO")
else:
    print("YES")