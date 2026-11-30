N = int(input())
f = 0
for _ in range(N):
    name = input().strip()
    if f == 0 and name == 'yonsei':
        f = 1
        print('Yonsei Won!')
        continue
    if f == 0 and name == 'korea':
        f = 1
        print('Yonsei Lost...')
        continue
