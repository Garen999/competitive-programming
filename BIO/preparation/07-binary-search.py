numbers = [2, 5, 8, 12, 16, 23, 38, 45]

def binary_search(array, target):
    left = 0
    right = len(array)-1

    while left <= right:
        mid = (left + right)//2
        if array[mid] == target:
            return mid
        elif array[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1

print(binary_search(numbers, 23))  
print(binary_search(numbers, 2))   
print(binary_search(numbers, 45))  
print(binary_search(numbers, 10))  

# must already be sorted
# elements are not deleted just removed from search range

## Complexity
# Best: O(1)
# Average: O(log n)
# Worst: O(log n)