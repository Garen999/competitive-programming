numbers = [4, 7, 2, 9, 3, 7, 1]
total = 0
count = 0
maximum = numbers[0]
minimum = numbers[0]

for number in numbers:
    total += number

    if number > maximum:
        maximum = number

    if number < minimum:
        minimum = number

    if number == 7:
        count +=1

print(total, count, minimum, maximum)