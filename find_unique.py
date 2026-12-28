def find_unique(numbers):
    counts = {}
    for i in numbers:
        if i in counts:
            counts[i] += 1
        else:
            counts[i] = 1
    for i in counts:
        if counts[i]== 1:
            return i