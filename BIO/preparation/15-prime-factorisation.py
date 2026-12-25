import math

def prime_factors(n):
    factors = []
    for i in range(2, int(math.sqrt(n))+1):
        while n % i == 0:
            factors.append(i)
            n//=i
    if n > 1:
        factors.append(n)
    return factors

## Complexity
# Time: O(√n)
# Auxiliary space: O(log n), because the factor list can contain up to O(log n) prime factors

def count_prime_factors(n):
    count = 0
    for i in range(2, int(math.sqrt(n))+1):
        while n % i == 0:
            count +=1
            n//=i
    if n > 1:
        count +=1
    return count

# without using prime factors function
## Complexity
# Time: O(√n)
# Auxiliary space: O(1)

if __name__ == "__main__":
    print(
        prime_factors(12), count_prime_factors(12),
        prime_factors(60), count_prime_factors(60),
        prime_factors(17), count_prime_factors(17)
    )