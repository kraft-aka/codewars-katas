def deaf_grandma(you):
    replies = []
    for word in you:
        if word.isupper() and word != "BYE":
            replies.append("NO, NOT SINCE 1938!")
        elif not word.isupper():
            replies.append("HUH?! SPEAK UP, SONNY!")
        elif word == "BYE":
            replies.append("OK, BYE!")
            break                 
    return replies