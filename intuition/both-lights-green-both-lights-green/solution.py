def chance_both(log):
    # log: a list of days, each [first_green, second_green]: 1 if that light was green that day, 0 if not
    # return the chance that both lights are green on a day
    temp = 0.0
    for l in log:
        if l[0] == 1 and l[1] == 1:
            temp += 1
    return temp/len(log)

