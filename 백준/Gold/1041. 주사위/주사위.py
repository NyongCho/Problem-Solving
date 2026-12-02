n = int(input())
nums = list(map(int, input().split()))

if n == 1:
    print(sum(nums) - max(nums))
    exit()

x, y, z = sorted([min(nums[0], nums[5]), min(nums[1], nums[4]), min(nums[2], nums[3])])


sum1 = ((n-2)**2 * 5 + (n-2)*4)* x
sum2 = ((n-2)*4*2 + 4) * (x+y)
sum3 = 4 * (x+y+z)

print(sum1 + sum2 + sum3)