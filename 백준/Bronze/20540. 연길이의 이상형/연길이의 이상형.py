mbti = [['I', 'E'], ['N', 'S'], ['T', 'F'], ['J', 'P']]

a = input().strip()

for i, e in enumerate(a):
    print(mbti[i][mbti[i].index(e)^1], end='')