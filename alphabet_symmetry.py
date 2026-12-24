def solve(strings : list[str]) -> list[int]:
    letters = "abcdefghijklmnopqrstuvwxyz"
    res = []
    for i in strings:
        counter = 0
        for idx, el in enumerate(i.lower()):
            if idx == letters.find(el):
                counter += 1
        res.append(counter)
    return res