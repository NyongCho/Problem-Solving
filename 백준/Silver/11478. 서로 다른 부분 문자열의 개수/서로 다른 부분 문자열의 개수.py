S = input().strip()
sub = []

for i in range(len(S)):
    for j in range(i, len(S)):
        sub.append(S[i:j+1])

print(len(set(sub)))