import sys


def solution(nums):
    nums.sort()
    n = len(nums)
    median = nums[n // 2]
    total = 0
    for i in nums:
        a = abs(i - median)
        total += a
    return total


def main():
    with open(sys.argv[1], 'r', encoding='utf-8') as f:
        nums = list(map(int, f.read().split()))
        total = solution(nums)
        if total > 20:
            print('20 ходов недостаточно для приведения всех элементов массива к одному числу')
        else:
            print(total)


main()
