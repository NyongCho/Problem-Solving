n = int(input())

for i in range(n):
    line = input().strip().split()
    id = line[0]
    strategy, management, technology = map(int, line[1:])
    total = strategy+management+technology

    print(f'{id} {total} ', end='')
    if (strategy >= 35*0.3 and management >= 25*0.3) and (technology >= 40*0.3 and total >= 55):
        print('PASS')
    else:
        print("FAIL")
