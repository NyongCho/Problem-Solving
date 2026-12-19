import sys

def solve():
    tokens = sys.stdin.read().split()
    if not tokens:
        return

    k = int(tokens[0])
    pos = 1

    out = []
    for case_num in range(1, k + 1):
        n = int(tokens[pos])
        s = int(tokens[pos + 1])
        d = int(tokens[pos + 2])
        pos += 3

        limit = s * d
        total = 0

        for _ in range(n):
            dist = int(tokens[pos])
            val = int(tokens[pos + 1])
            pos += 2
            if dist <= limit:
                total += val

        out.append(f"Data Set {case_num}:\n{total}\n")

    sys.stdout.write("\n".join(out))

if __name__ == "__main__":
    solve()
