x, y = map(int, input().strip().split())

a = 100-x
b = 100-y
q = (a*b)//100
r = (a*b)%100
c = 100-(a+b)
d = a*b

print(a,b,c,d,q,r)
print(c+q, r)