numbers = [3, 5, 2, 4]

def recursive_sum(array):
    if len(array) == 0:
        return 0
    return array[0] + recursive_sum(array[1:])

def is_palindrome(word):
    if len(word) <= 1:
        return True

    if word[0] != word[-1]:
        return False
    else:
        return is_palindrome(word[1:-1])

print(recursive_sum(numbers))
print(is_palindrome("racecar"))
print(is_palindrome("python"))  
print(is_palindrome("abba"))

## Complexity
# Time: O(n)
# Auxiliary space: O(n) due to recursive calls and string slicing.