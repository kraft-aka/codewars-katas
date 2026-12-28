def scrolling_text(text):
    res = []
    for i in range(len(text)):
        part = text[:i]
        rest = text[i:]
        res.append(rest.upper() + part.upper())
    return res