numbers = [5, 3, 8, 1, 9, 2]

def insertion_sort(array):
    for i in range(1,len(array)):
        current_element = array[i]
        for j in range(0,i):
            if current_element < array[j]:
                array.pop(i)
                array.insert(j, current_element)
                break
    return array

print(insertion_sort(numbers))

## Complexity
# Best case: O(n) - already sorted and each element has one comparison
# Average case: O(n^2) - elements need shifting on average
# Worst case: O(n^2) - reverse sorted, requires maximum shifting