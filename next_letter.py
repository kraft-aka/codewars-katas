def next_letter(s):
    letters = list("abcdefghijklmnopqrstuvwxyz")
    caps = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    res = ""
    for i in range(len(s)):
        if s[i] in letters:
            idx = letters.index(s[i])
            if idx == 25:
                res += letters[0]
            else:
                res += letters[idx+1]
        elif s[i] in caps:
            idx = caps.index(s[i])
            if idx == 25:
                res += caps[0]
            else:
                res += caps[idx+1]
        else:
            res += s[i]
    return res