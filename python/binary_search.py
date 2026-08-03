# Binary Search Algorithms

def binary_search(nums, element, low_pos, high_pos):
    #Something wrong
    if low_pos > high_pos:
        return None

    middle_pos = (low_pos+high_pos) // 2
    if element == nums[middle_pos]:
        return middle_pos
    elif element < nums[middle_pos]:
        return binary_search(nums, element, low_pos, middle_pos-1)
    else:
        return binary_search(nums, element, middle_pos+1, high_pos)


def binary_search_p(nums, element):
    middle_pos = (len(nums)) // 2
    if element == nums[middle_pos]:
        return middle_pos
    elif element < nums[middle_pos]:
        return binary_search_p(nums[:middle_pos], element)
    else:
        return binary_search_p(nums[middle_pos+1:], element)


def binary_search_iteractive(nums, element):
    middle_pos = (len(nums)) // 2
    if element == nums[middle_pos]:
        return middle_pos
    elif element < nums[middle_pos]:
        return binary_search_p(nums[:middle_pos], element)
    else:
        return binary_search_p(nums[middle_pos+1:], element)


print(binary_search([2, 4, 5, 6, 7, 8, 12, 13, 16, 21, 25, 27], 16, 0, 11))

    