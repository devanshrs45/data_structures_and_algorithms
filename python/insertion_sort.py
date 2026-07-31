
def insertion_sort(nums):
    for n in range(1, len(nums)):
        temp = nums[n]
        i = n - 1
        while i >= 0 and nums[i] > temp:
            nums[i + 1] = nums[i]
            i -= 1
        nums[i+1] = temp

    return nums

print(insertion_sort([3, 4, 6, 2, 5, 8, 7, 2]))