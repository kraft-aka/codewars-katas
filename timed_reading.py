def timed_reading(max_length, text):
    read = []
    for word in text.replace("?", "").replace("'", "").split(" "):
        if len(word) <= max_length:
            read.append(word)
    return len(read)