a,b,c = map(int, input().strip().split())

if a == b and b != c:
    print('C')
elif a == c and a != b:
    print('B')
elif b == c and a != b:
    print('A')
else:
    print('*')