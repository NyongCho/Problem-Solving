n = int(input())

a = ['a', 'e', 'i', 'o', 'u']

for i in range(n):
    x = input().strip()
    cnt = 0
    for e in x:
        if e in a:
            cnt+=1

    print(f'The number of vowels in {x} is {cnt}.')