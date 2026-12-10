import sys
from collections import deque
input = sys.stdin.readline

N = int(input())

stack = deque()
total = 0

for current_time in range(N):
    text = input().strip()

    if text[0] == '1':
        _, score, cost = map(int, text.split())

        stack.append([cost, score])

    if not stack:
        continue

    stack[-1][0] -= 1

    if stack[-1][0] == 0:
        total += stack.pop()[1]

print(total)