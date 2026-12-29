def kooka_counter(lg):
    total = 0
    current = ""
    
    for i in range(0,len(lg),2):
        if lg[i] != current:
            current = lg[i]
            total += 1
    return total