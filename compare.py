def compare(s1, s2):
    if s1 is None or not s1.isalpha():
        s1=""
    if s2 is None or not s2.isalpha():
        s2 = ""

    sum1=0
    sum2=0
    for i in s1.upper():
        sum1 += ord(i)
    for i in s2.upper():
        sum2 += ord(i)        
    return sum1 == sum2