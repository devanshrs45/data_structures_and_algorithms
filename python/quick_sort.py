import time
from insertion_sort import insertion_sort

def partition(nums, first=0, last=1):
    x = nums[last]
    i = first - 1
    j = last + 1
    while True:
        j -= 1
        while nums[j] > x:
            j -= 1

        i += 1
        while nums[i] < x:
            i += 1

        if i < j:
            nums[i], nums[j] = nums[j], nums[i]
        else:
            return j

print(partition([17, 12, 6, 19, 23, 8, 5, 10, 100], 0, 8))

def quick_sort(nums, first=0, last=17):
    if first < last:
        q = partition(nums, first, last)
        quick_sort(nums, first, q)
        quick_sort(nums, q+1, last)
    return nums


def run(func):
    sum = 0
    for _ in range(100000):
        start = time.perf_counter()
        ans = func([2, 3, 4, 6, 1, 3, 6, 7,8, 12, 11, 3, 2, 9, 5, 3, 6, 3])
        end = time.perf_counter()
        sum += end - start
    print(f"{func} -> {ans}  |  {round(sum, 5)}")

run(quick_sort)
run(insertion_sort)