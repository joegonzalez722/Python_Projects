nums = [1, 2, 3, 4]
total = 0

for n in nums:
    if n % 2 == 0:
        total += n
print(total)
pass

def find_largest(numbers):
    largest = numbers[0]
    for n in numbers:
        if n >largest:
            largest = n
    return largest