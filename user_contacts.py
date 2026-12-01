def user_contacts(data):
    d = {}
    for i in data:
        if len(i) == 2:
            d[i[0]]=i[-1]
        else:
            d[i[0]]=None
    return d