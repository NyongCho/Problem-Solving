n = int(input())
stu_ans = []

for _ in range(n):
    stu_ans.append(input().strip())

cnt = 0 
for x in stu_ans:
    ans = input().strip()

    if x == ans:
        cnt += 1

print(cnt)