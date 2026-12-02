def move_vowels(input): 
    v = ""
    c = ""
    for i in input:
        if i in list("aeiuo"):
            v += i
        else:
            c += i
    return c+v