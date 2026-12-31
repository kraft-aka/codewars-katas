def minimum_sum(values, n):
    if not values or len(values) == 0 or n == 0:
        return 0
    if n > len(values):
        n = len(values)
    else:
        new_vals = sorted(values)
        return sum(new_vals[0:n])

def maximum_sum(values, n):
    if not values or len(values) == 0 or n == 0:
        return 0
    if n > len(values):
        n = len(values)
        new_vals = sorted(values, reverse = True)
        return sum(new_vals[0:n])
    else:
        new_vals = sorted(values, reverse = True)
        return sum(new_vals[0:n])