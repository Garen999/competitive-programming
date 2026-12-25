import math

def is_prime(n):
    if n < 2:
        return False

    for i in range(2,int(math.sqrt(n))+1):
        if n % i == 0:
            return False
    return True

print(is_prime(2))
print(is_prime(7))
print(is_prime(9))
print(is_prime(17))
print(is_prime(1))

## Complexity
# Time: O(sqrt n) — you only test potential divisors up to the square root.
# Auxiliary space: O(1) — you use a constant amount of additional memory.