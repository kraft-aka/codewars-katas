def help_zoom(key):
    if len(key) == 2:
        return "No"
    if len(key) == 0:
        return "Yes"
    center_point = int(len(key) / 2) 
    
    if len(key) % 2 == 0:
        left = key[:center_point]
        right = key[center_point:]
    else:
        left = key[:center_point]
        right = key[center_point+1:]
        
    right_reversed = list(reversed(right))
    if left == right_reversed:
        return "Yes"