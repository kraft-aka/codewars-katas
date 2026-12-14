def validate_pin(pin):
    count = 0
    if len(pin) == 4 or len(pin) == 6:
        for i in pin:
            if i in list("0123456789"):
                count += 1
    
    return count == 4 or count == 6