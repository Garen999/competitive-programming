numbers1 = [8, 3, 6, 2, 9, 1, 7, 4]
numbers2 = [1,2,3,4,5,6,7,8]
numbers3 = [8,7,6,5,4,3,2,1]
numbers4 = [1,1,2,3,4,5,6,7]
numbers5 = [1,2,3,4,5,6,7]

def merge_sort(array):
    midpt = len(array)//2

    if len(array) > 1:
        merged_array = []
        left = merge_sort(array[:midpt])
        right = merge_sort(array[midpt:])
        left_pointer = 0
        right_pointer = 0

        while left_pointer < len(left) and right_pointer < len(right):
            if left[left_pointer] < right[right_pointer]:
                merged_array.append(left[left_pointer])
                left_pointer+=1
            else:
                merged_array.append(right[right_pointer])
                right_pointer+=1

        if left_pointer >= len(left):
            for i in range(right_pointer, len(right)):
                merged_array.append(right[i])
        elif right_pointer >= len(right):
            for j in range(left_pointer, len(left)):
                merged_array.append(left[j])

        return merged_array
    
    else:
        return array

print(merge_sort(numbers1))
print(merge_sort(numbers2))
print(merge_sort(numbers3))
print(merge_sort(numbers4))
print(merge_sort(numbers5))

# uses divide and conquer
## Complexity
# Case-Time complexity
# Best-O(nlog n) as even if array is sorted, it is still split recursively processed and merged
# Average-O(nlog n) as halving list repeatedly creates log2 n levels and n elements are iterated through at each level
# Worst-O(nlog n)
# Auxiliary space-O(n) as the number of elements held across the sublists is proportional to n