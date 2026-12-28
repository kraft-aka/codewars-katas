def wave(people):
    wave = []
    for i in range(len(people)):
        s = ""
        start = people[:i]
        cap = people[i].upper()
        rest = people[i+1:]
        if people[i]!= " ":
            s += start + cap + rest
            wave.append(s)
    return wave