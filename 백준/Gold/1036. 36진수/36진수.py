N = int(input())

nums = [0 for _ in range(36)]
total = 0

for i in range(N):
    n36 = input().strip()

    exp = 0
    for e in n36[::-1]:
        x = int(e, 36)
        nums[x] += 36**exp
        total += x*(36**exp)
        exp+= 1

k = int(input())

extra = sum(sorted([(35-x)*nums[x] for x in range(36) if nums[x] != 0], reverse=True)[:k])

total += extra

ans = [0] if total == 0 else []

s = 36
while total > 0:
    x = total%s
    total //=s
    ans.append(x)

for e in ans[::-1]:
    if e <= 9:
        print(e,end="")
    else:
        print(chr(65+e-10), end="")