def even_numbers_before_fixed(seq, fixed_el):
    total = 0
    
    if fixed_el in seq:
        new_seq = seq[:seq.index(fixed_el)]
        for i in new_seq:
            if i % 2 == 0:
                total += 1
    else: 
        total = -1
    return total