def boba_drunk(width, bobas):
    passed = 0
    if len(bobas) == 0:
        return passed
    else:
        for i in bobas:
            if width >= i:
                passed += 1
                width -= 1
            else:
                return passed
    return passed