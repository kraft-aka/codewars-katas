def ranking(ppl):
    ranked = sorted(ppl,key=lambda k:(-k["points"],k["name"]))
    for i in range(len(ranked)):
        if i > 0 and ranked[i]["points"] == ranked[i-1]["points"]:
            ranked[i]["position"] = ranked[i-1]["position"]
        else:
            ranked[i]["position"]=i+1
    return ranked