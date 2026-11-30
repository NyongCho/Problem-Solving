def dec2digit36(n:str) -> int:
    x = ord(e)
    if x <= 57:
        x = x-48
    else:
        x = x-55

    return x
    

N = int(input())

nums = [[0 for _ in range(51)]for _ in range(36)]
total = 0

for i in range(N):
    n36 = input().strip()

    exp = 0
    for e in n36[::-1]:
        x = dec2digit36(e)
        nums[x][exp] += 1
        total += x*(36**exp)
        exp+= 1

k = int(input())

m = []
for x in range(0, 36):
    tmp = total

    for idx, n in enumerate(nums[x]):
        tmp += (36**idx) * (35-x) * n
    
    m.append([x, tmp-total])


m.sort(key=lambda x: x[1], reverse=True)
extra = sum([e[1] for e in m[:k]])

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