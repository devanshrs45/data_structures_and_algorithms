

def merge(nums, lower, middle, upper):
    pass



def merge_sort(nums, lower, upper):
    if lower < upper:
        middle = (lower+upper) // 2
        merge_sort(nums, lower, middle)
        merge_sort(nums, middle+1, upper)
        merge(nums, lower, middle, upper)

