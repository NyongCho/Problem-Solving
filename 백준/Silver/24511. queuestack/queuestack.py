import sys
input = sys.stdin.readline

N = int(input())
A = list(map(int, input().strip().split()))
B = list(map(int, input().strip().split()))

M = int(input())
C = list(map(int, input().strip().split()))

real = []

for i in range(N-1, -1, -1):
    if A[i] == 0:
        real.append(B[i])

real += C

print(*real[:M])