numbers = [8, 3, 12, 5, 9, 2]

def linear_search(array, target):
    for i in range(len(array)):
        if array[i] == target:
            return i
    return -1

print(linear_search(numbers, 5))  
print(linear_search(numbers, 12)) 
print(linear_search(numbers, 7)) 

## Complexity
# Best case: O(1) — target is first.
# Average case: O(n).
# Worst case: O(n) — target is last or absent.
# Space: O(1) for an iterative implementation.