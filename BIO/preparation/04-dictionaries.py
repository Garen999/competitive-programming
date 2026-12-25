numbers = [2, 3, 2, 5, 3, 2, 7, 5, 3, 8]
word = "MISSISSIPPI"

def frequency(array):
    element_frequency = {}
    for element in array:
        if element in element_frequency:
            element_frequency[element] +=1
        else:
            element_frequency[element] = 1
    return element_frequency

print(frequency(numbers), frequency(word))

## Complexity
# This algorithm has an average time complexity O(n), where n is the number of elements.
# - Each dictionary lookup is average O(1).
# - You iterate through the input once.
# - The dictionary stores at most k distinct elements, so space complexity is O(k).



