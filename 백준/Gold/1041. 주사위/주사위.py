n = int(input())
nums = list(map(int, input().split()))

if n == 1:
    print(sum(nums) - max(nums))
    exit()

coms1 = [[0], [1], [2], [3], [4], [5]]
coms2 = [[0,1], [0,2], [0,3], [0,4], [1,2], [1,3], [2,4], [3,4], [1,5], [2,5], [3,5], [4,5]]
coms3 = [[0,1,2], [0,1,3], [0,2,4], [0,3,4], [1,2,5], [1,3,5], [2,4,5], [3,4,5]]

coms = [[], coms1, coms2, coms3]

minimum = [0, float('inf'), float('inf'), float('inf')]
mini_max = [[], [], [], []]

for i in range(1,4):
    current_minimum = float('inf')
    for j in coms[i]:
        current_sum = sum([nums[x] for x in j])
        if current_minimum > current_sum:
            current_minimum = current_sum
            mini_max[i] = max([nums[x] for x in j])
    minimum[i] = current_minimum

sum1 = (n-2)**2 * minimum[1] * 6 if n > 2 else 0
sum2 = (n-2)*4*3 * minimum[2] if n > 2 else 0
sum3 = 8 * minimum[3]

bottom1 = (n-2)**2 * minimum[1] if n > 2 else 0
bottom2 = (n-2)*4 * mini_max[2] if n > 2 else 0
bottom3 = 4 * mini_max[3] if n > 1 else 0
bottom = bottom1 + bottom2 + bottom3

print(sum1 + sum2 + sum3 - bottom)