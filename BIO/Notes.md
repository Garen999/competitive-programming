## General
- Parameters are the variables passed through a function when it is declared
- Arguments are the variables passed through a created function
- when assigning variables' values with the same value you cannot do e.g. sum, count = 0, they must be separately assigned
- avoid naming variables built in python functions
- you can do one lined if-else statements but not if-elif-else statements
- you can chain multiple different functions on a single line
- you can do one lined for statements
- when returning a value don't use a one lined if-else statement if only one part of the if else statement is returning a value
- for range(start, stop), stop isn't inlcuded
- ... is a expression that creates a constant value that is often ignored so can be used as a placeholder
- pass is a statement that means no action and can be used as a placeholder
- continue is a statement that ignores next lines and moves on to next iteration
- break is a statement that ends the whole iteration
- if __name__ == "__main__": separates reusable logic that can be imported into other files and code that runs tests or starts programs
- use # for comments
- use """ for a multiline string literal that works across multiple lines which can become a docstring to document the purpose of functions/classes/methods/modules
- greedy algorithms make the best decison based off of the current situation without considering the whole problem
- use = for assignment and == for comparison
- Memoization is a computing optimization technique that stores the output of an expensive function call and returns the cached result when the same inputs occur again. 
- you can give a function optional parameters by setting a default value when defining the function
- min(a, b) returns the smallest number out of a and b
- max(a, b) returns the smallest number out of a and b

## Programming Practice
Situation	Use
Explain what a function does	Docstring
Explain a complicated decision	Comment
Explain an algorithm's purpose	Docstring or short comment
State obvious operations	Neither
Record complexity	Comment, often above/below the function

Python follows a convention called PEP 8.

Generally, put one space on either side of operators:
Correct	Avoid
a + b	a+b
a * b	a*b
n % 2	n%2
exponent //= 2	exponent//=2
x == 5	x==5

This applies to:
- Arithmetic: +, -, *, /, //, %, **
- Comparisons: ==, !=, >, <
- Assignment: =, +=, //=
Exceptions: Don't put spaces around = when used for keyword arguments or default parameter values.

PEP 8 also recommends:
Situation	Convention
After commas	One space
After colons in dictionaries	One space
Around = in assignments	One space
Between functions	Two blank lines
Between methods in a class	One blank line
Indentation	Four spaces

PEP 8 spacing – always use spaces around operators.
Docstrings – give reusable functions a short description.
Complexity comments – document time and auxiliary space complexity.
Meaningful variable names – prefer result over res in larger programs, although short names are fine in algorithms.
Avoid unnecessary comments – explain reasoning, not obvious syntax.
Use if __name__ == "__main__": when practising larger programs or organising reusable functions.

## Strings
### Functions
- string.upper() converts a string into all uppercase
- string.lower() converts a string into all lowercase
- string.isalnum() checks if all characters of a string are alphaumeric (either a letter or number)
- string.join(iterable) joins all items in an iterable using the string as a separator
### Splicing
sequence[start:stop:step]
- start - where to begin
- stop - where to stop (not included)
- step - how many positions to move each time

## Lists
### Functions
- sum
- max
- min
- list.insert(index, item)
- list.index(item)
- list.pop(index)
### Information
- [item] * num, creates a list with num instances of the item
### Nested Lists
- len(nested_list) - number of rows in a nested list
- len(nested_list[0]) - number of coloumns in a nested list (assuming a rectangular grid)
### Immutable Objects
Examples: List, Dictionary, Set
- b = a, means that if b is changed a will also be changed
- b = a.copy(), means that if the inner objects of b are changed a's inner objects will be changed but the outer object is not affected
- b - a.deepcopy(), means that if b is changed, a will not be affected

## Dictionaries
### Functions
- dictionary.items() accesses all keys and values in dictionary
- dictionary.keys() accessess all keys in dictionary
- dictionary.values() accesses all values in dictionary
- dictionary.update({key: value}) adds a new item to the dictionary
### Information
- dictionary = {} initialises an empty dictionary
- dictionary[key] accesses a specific dictionary value based off of the corresponding key, which can be used to change or add a new item in the dictionary
- if you are iterating through a dictionary and do e.g. element in dictionary that will access all the dictionary's keys
- key in dictionary, checks if a key exists

## Sets
### Functions
- set.add() adds an item to a set
- set(list) creates a set from a list, which will have only unique items
### Operators
- a | b is union which combines both sets, keeping each element once
- a & b is intersection which keeps elements that appear in both sets
- a - b is difference which keeps elements in a that are not in b
### Information
- a set is a collection of unqiue items
- set() initialises an empty set

## Complexity
### Types
- Polynomial: O(n^k) - normally for nested loops
- Exponential: O(c^n)
- Factorial: O(n!)
- Linear: O(n) - normally for single loops
- Constant: O(1)
- Linearthmic: O(n log n)
- Logarithmic: O(log n) - normally for halving possibilities
### Information
- You sum time complexities in a function and the largest power is the time complexity of whole function
- values.sort() uses Timesort which is linearthmic 

## Recursion
### Patterns
Linear recursion, e.g. mystery(n-1), Often O(n)
Branching recursion e.g. mystery(n-1) + mystery(n-2), Can be O(2^n)
Factorial recursion e.g. n * mystery(n-1), O(n)
### Information
- base case stops function from infinitely calling itself
- for a recursive function that returns itself twice, the time complexity is O(2^n) as the number of recursive calls grow exponentially as each call generates 2 extra calls

## Number Theory
### Functions
- math.sqrt(n) square roots a number
- math.gcd(a,b) finds the greatest common divisor of a and b
- abs(n) returns the absolute value of a number
- pow()
- math.factorial(n)
- math.isinf(n) checks if a number is infinite
### Constants
- math.inf and float('inf') are positive infinity constants
- -math.inf and float('-inf') are negative infinity constants
- math.nan and float('nan') 
### Identities
- lcm(a,b) = abs((a * b) // gcd(a,b))
- modular multiplication identity: (a * b) % m = ((a % m) * (b % m)) % m
- factorial: n! = n(n-1)(n-2) * ... * 2 * 1
- permuatation: P(n, r) or nPr = n!/(n-r)! = nCr * r!
- combination: C(n, r) or nCr = n!/r!(n-r)!
### Information
- when checking if a number is prime, you should check the divisibilty of numbers from 2 to sqrt n
- avoid floating point comparisons
- when working with integers always use // 
- you can represent a comma in a number with _ so it is clearer e.g. 1,000,000 would be 1_000_000
- if you repeatedly square a result the time complexity improves from O(n) to O(log n) so it is more efficient than repeated multiplication

## Dynamic Programming
### When there is a sequence and greedy doesn't work when do you use DP?
- Finding superlatives e.g. max, min, longest, shortest
- Counting number of ways
- Finding if something is possible
### How to Solve
- Define sub-problem which also includes base cases
- Use connecting formula
### Approaches
- Memoization (top-down) uses recursion
- Tabulation (bottom-up) uses iteration
### Patterns
- Optimisation over possible transistions
- Weighted optimisation
- Choosing between 2 states