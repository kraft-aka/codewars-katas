def solve(a, b):
    a_sum = 0
    b_sum = 0
    
    for i in range(len(a)):
        if a[i] > b[i]:
            a_sum += 1
        elif a[i] < b[i]:
            b_sum += 1
        else:
            pass
    if a_sum > b_sum:
        return f"{a_sum}, {b_sum}: Alice made \"Kurt\" proud!"
    elif a_sum < b_sum:
        return f"{a_sum}, {b_sum}: Bob made \"Jeff\" proud!"
    else:
        return f"{a_sum}, {b_sum}: that looks like a \"draw\"! Rock on!"