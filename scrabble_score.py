def scrabble_score(st): 
    score = 0
    for i in st.replace(" ","").upper():
        score += dict_scores[i]
    return score