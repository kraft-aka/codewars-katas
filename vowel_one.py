def vowel_one(s):
    res = ""
    for i in s.lower():
        if i in list("aeiou"):
            res += "1"
        else:
            res += "0"
    return res