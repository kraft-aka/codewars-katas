def golf_score_calculator(par_str, score_str):
    total = 0
    for i in range(len(par_str)):
        total += int(score_str[i]) - int(par_str[i])
    return total