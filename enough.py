def enough(cap, on, wait):
    if cap - 1 >= on + wait:
        return 0
    else:
        return abs(cap - (on + wait))