def gcd(a, b):
    a = abs(a)
    b = abs(b)
    while b != 0:
        temp = a
        a = b
        b = temp % b
    return a

def lcm(a, b):
    if a ==0 or b== 0:
        return 0
    return abs((a*b)//gcd(a,b))

if __name__ == "__main__":
    print(gcd(48,18))
    print(gcd(100,25))
    print(gcd(17,13))

    print(lcm(12,18))
    print(lcm(-5,7))
    print(lcm(0,8))

## Complexity
# Time: O(log(min(a,b)))
# Auxiliary space: O(1)