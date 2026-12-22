def house_numbers_sum(inp):
    zero = inp.index(0)
    if inp[0] == 0:
        return 0
    else:
        return sum(inp[:zero])