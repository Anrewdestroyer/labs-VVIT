def calculator_average(numbers):
    s = 0
    for i in range(len(numbers)):
        s = s + numbers[i]
    return s / len(numbers)
def find_min(numbers):
    mi = numbers[0]
    for i in range(1, len(numbers)):
        if mi > numbers[i]:
            mi = numbers[i]
    return mi
def find_max(numbers):
    ma = numbers[0]
    for i in range(1, len(numbers)):
        if ma < numbers[i]:
            ma = numbers[i]
    return ma