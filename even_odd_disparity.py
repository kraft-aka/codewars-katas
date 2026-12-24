def solve(a):
    even = [i for i in a if isinstance(i, int) and i % 2 == 0] 
    odd = [i for i in a if isinstance(i, int) and i % 2 != 0]
    return len(even) - len(odd)