def gematria(s):
    letter_values = {
    'a': 1,
    'b': 2,
    'c': 3,
    'd': 4,
    'e': 5,
    'f': 6,
    'g': 7,
    'h': 8,
    'i': 9,
    'k': 10,
    'l': 20,
    'm': 30,
    'n': 40,
    'o': 50,
    'p': 60,
    'q': 70,
    'r': 80,
    's': 90,
    't': 100,
    'u': 200,
    'x': 300,
    'y': 400,
    'z': 500,
    'j': 600,
    'v': 700,
    'w': 900
    } 
    special_list = [
    '!', '@', '#', '$', '%', '^', '&', '*',
    '(', ')', '-', '_', '+', '=', '[', ']'," ",
    '{', '}', ';', ':', "'", '"', ',', '.',
    '<', '>', '/', '?', '\\', '|', '~', '`',
    '0', '1', '2', '3', '4', '5', '6', '7', '8', '9'
]
    total = 0
    clean_str = ""
    for i in s:
        if i not in special_list:
            clean_str += i
            
    for i in clean_str.strip().lower():
        total += letter_values[i]

    return total