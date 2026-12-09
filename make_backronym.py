#preloaded variable: "dictionary"

def make_backronym(acronym):
    res = ""
    for i in acronym.upper():
        print(i, dictionary[i])
        res += dictionary[i] + " "
    return res.strip()