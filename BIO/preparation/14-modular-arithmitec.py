import math

def is_divisible(a, b):
    return a % b == 0

## Complexity
# Time complexity: O(1)
# Auxiliary space: O(1)

def count_divisors(n):
    count = 0
    for i in range(1, int(math.sqrt(n))+1):
        if i * i == n:
            count +=1
        elif n % i == 0:
            count +=2 
    return count

## Compelxity
# Time: O(√n) as each divisor has a matching divisor so you only have to check up root n 
# Auxiliary space: O(1)

if __name__ == "__main__":
    print(
        is_divisible(15, 3),
        is_divisible(17, 5),
        is_divisible(100, 10),
        is_divisible(0, 7), 
        count_divisors(6),
        count_divisors(12),
        count_divisors(17),
        count_divisors(1)
    )