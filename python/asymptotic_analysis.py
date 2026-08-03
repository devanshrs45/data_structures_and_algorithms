#TIme of return averages avg[i] from nums[0] to nums[i] in a list nums

import time


def asymptotic_long(nums):
    #n^2
    avg = []
    for i in range(len(nums)):
        sum = 0
        for j in range(i + 1):
            sum += nums[j]
        avg.append(round(sum / (i + 1), 3))
    return avg


def asymptotic_short(nums):
    #n
    avg = []
    sum = 0
    for i in range(len(nums)):
        sum += nums[i]
        avg.append(round(sum / (i + 1), 3))
    return avg


def asymptotic_sum(nums):
    #n^2
    avg = []
    for i in range(len(nums)):
        avg.append(round(sum(nums[:i+1]) / (i + 1), 3))
    return avg


def run(func):
    sum = 0
    for _ in range(10000):
        start = time.perf_counter()
        ans = func([2, 3, 4, 6, 1, 3, 6, 7, 9, 5, 3, 6, 3])
        end = time.perf_counter()
        sum += end - start
    print(f"{func} -> {ans}  |  {round(sum, 5)}")

run(asymptotic_long)
run(asymptotic_sum)
run(asymptotic_short)

    
