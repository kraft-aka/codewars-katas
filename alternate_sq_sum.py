def alternate_sq_sum(arr):
    res = 0
    for i in range(len(arr)):
        if i % 2 == 1:
            mult = arr[i] ** 2
            res += mult
        else:
            res += arr[i]
    return res