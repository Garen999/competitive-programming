def modular_power(base, exponent, modulus):
    """Efficiently calculates the remainder of a large exponential"""
    res = 1

    while exponent > 0:
        # when exponent is odd, a copy of base is separated and multiplied into result
        if exponent % 2 != 0:
            res = res * base % modulus 

        # uses modular multiplication identity but builds up powers by repeatedly squaring base rather than starting with the successive power of the base
        base = (base ** 2) % modulus
        exponent //= 2

    return res

# Complexity:
# Time - O(log exponent)
# Auxillary Space - O(1)

if __name__ == "__main__":
    print(
        modular_power(5, 20, 11),
        modular_power(2, 10, 7), 
        modular_power(3, 4, 5), 
        modular_power(2, 100, 13)
    )