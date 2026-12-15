def projectPartners(n):
    pairs = 0
    for i in range(n):
        for j in range(i+1, n):
            pairs += 1
    return pairs