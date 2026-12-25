numbers = [4, 7, 2, 4, 9, 7, 1, 5]

def has_duplicates(array):
    unique_array = set()
    for element in array:
        if element in unique_array:
            return True
        else:
            unique_array.add(element)
    return False
        
print(has_duplicates(numbers))

## Complexity
# Time: O(n) average — one pass through the list, with average O(1) set membership checks.
# Space: O(n) worst case — if every element is unique, the set stores them all.