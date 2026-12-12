def find_largest(numbers):
    largest = numbers[0]
    for n in numbers:
        if n >largest:
            largest = n
    return largest

print(find_largest([3, 9, 2, 7]))
