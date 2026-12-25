import math

def min_steps(increments, n):
    '''determines the minimum number of steps required to exactly reach n'''
    dp = [math.inf] * (n + 1)
    dp[0] = 0 #when n is 0 0 increments are needed

    for i in range(1, n + 1): #by iterating you calculate the minimum number of steps needed for each number 1 to n
        for increment in increments:
            if i - increment >= 0: #checks if increment can be used
                dp[i] = min(dp[i], 1 + dp[i - increment]) #determines if using increment reduces number of steps

    return dp[n]

#Minimum Steps Complexity
#Time - O(nk) as you calculate n DP states and for each state k increments are checked
#Space - O(n) as the DP list contains n + 1 elements
#n - target anount
#k - number of available increments

def min_cost(jumps, n):
    '''Finds the minimum total cost to reach exactly n'''
    dp = [math.inf] * (n + 1)
    dp[0] = 0

    for i in range(1, n + 1):
        for jump in jumps:
            if i - jump[0] >= 0:
                dp[i] = min(dp[i], jump[1] + dp[i - jump[0]])

    return dp[n]

#Minimum Cost Complexity
#Time - O(nk) as you calculate n DP states and for each state k increments are checked
#Space - O(n) as the DP list contains n + 1 elements
#n - target anount
#k - number of available increments

def max_sum_without_adjacency(values):
    '''Find the maximum sum of elements without adjacency'''
    if len(values) == 0:
        return 0

    dp = [0] * (len(values) + 1) #dp tracks the max sum with the first n elements of the values

    dp[0] = 0

    if values[0] > 0:
        dp[1] = values[0]
    else:
        dp[1] = 0

    for i in range(2, len(values) + 1):
        dp[i] = max(dp[i - 1], values[i - 1] + dp[i - 2])

    return dp[len(values)]

#Maximum Sum Without Adjacency Complexity
#Time - O(n)
#Space - O(n)

def fib(n):
    '''Finds the nth number in the fibonacci sequence'''
    dp = [0] * (n + 1)

    dp[0] = 0

    if n >= 1:
        dp[1] = 1

    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]

    return dp[n]


def knapsack(items, capacity):
    '''Find the maximum value achievable without exceeding capacity'''
    dp = [[0] * (capacity + 1)] * (len(items) + 1)

    dp[0]



if __name__ == "__main__":
    print(
        min_steps([1, 3, 5], 7),
        min_cost([(1, 2), (3, 5), (5, 8)], 7),
        max_sum_without_adjacency([2, 7, 9, 3, 1]),
        fib(8),
        knapsack([(1,1), (3,4), (4,5), (5,7)], 7)
        )
