def show_sequence(n):
    sum = 0
    s = ""
    if n == 0:
        return "0=0"
    if n < 0:
        return f"{n}<0"
    
    for i in range(0,n+1):
        sum += i
        s += str(i)+ "+"
    return s[:-1]+" = "+str(sum)