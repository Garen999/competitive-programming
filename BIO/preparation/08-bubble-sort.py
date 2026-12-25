numbers = [5, 3, 8, 1, 9, 2]

def bubble_sort(array):
    for i in range(len(array)):
        swapped = False
        for j in range(len(array)-i-1):
            if array[j] > array[j+1]:
                temp = array[j]
                array[j] = array[j+1]
                array[j+1] = temp
                swapped = True

        if not swapped:
            break

    return array

print(bubble_sort(numbers))

## Complexity
# Case-Time complexity
# Best-O(n)
# Average-O(n^2)
# Worst-O(n^2)
# Auxiliary-space O(1)