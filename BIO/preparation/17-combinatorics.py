def factorial(n):
    """Returns n factorial"""
    if n == 0:
        return 1

    res = 1

    for i in range(1, n+1):
        res *= i

    return res

# Factorial Notes

# Complexity
#  - Time: O(n)
#  - Auxiliary Space: O(1)

def pascal_triangle(n):
    """Returns n rows of pascal's triangle"""
    triangle = []

    for i in range(n):
        row = []

        for j in range(i+1):
            if j == 0 or j == i:
                row.append(1)
            else:
                row.append(triangle[i - 1][j - 1] + triangle[i - 1][j])
                
        triangle.append(row)

    return triangle

# Pascal Triangle 

# Complexity
#  - Time: O(n^2)
#  - Auxillary Space: O(n^2)

def validate_inputs(n, r):
    """Validates Combinations and Permutations functions' inputs"""
    if r > n or r < 0 or n < 0:
        raise ValueError("r cannot be greater than n and neither r nor n can be less than 0")


def combinations_recursive(n, r):
    """Returns the number of ways to choose r objects from n in no specific order using recursion"""
    validate_inputs(n, r)

    if r == 0 or r == n:
        return 1

    return combinations_recursive(n - 1, r - 1) + combinations_recursive(n - 1, r)

# Naive Recursion Notes

# Complexity
#  - Time: O(2^n), for central values of r there is exponential growth
#  - Auxiliary Space: O(n)

def combinations_memoized(n, r, cache = None):
    """Returns the number of ways to choose r objects from n in no specific order using memoization"""
    validate_inputs(n, r)

    if cache is None:
        cache = {}

    if (n, r) in cache:
        result = cache[(n, r)]
    else:
        if r == 0 or r == n:
            return 1

        result = combinations_memoized(n - 1, r - 1, cache) + combinations_memoized(n - 1, r, cache)

        cache[(n, r)] = result

    return result

# Memoized Recursion Notes

# Complexity
#  - Time: O(nr)
#  - Auxillary Space: O(nr)

# Uses
# - Same subproblems are repeated
# - Overlapping subproblems
# - Many related results need to be calculated


def combinations(n, r):
    """Returns the number of ways to choose r objects from n in no specific order using factorial"""
    validate_inputs(n, r)
    return factorial(n) // (factorial(r) * factorial(n - r))


def permutations(n, r):
    """Returns the number of ways to choose r objects from n in a specific order"""
    validate_inputs(n, r)
    return combinations(n, r) * factorial(r)


if __name__ == "__main__":
    print(
        factorial(2),
        factorial(6),
        combinations(5, 2), combinations_recursive(5,2), combinations_memoized(5, 2),
        combinations(6, 3),
        combinations(10, 0),
        permutations(10, 4),
        f"\nComittee and Chairperson Options: {combinations(8, 3) * 3}",
    )