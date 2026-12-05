def chance_shared(people, days):
    # people: how many people are in the room
    # days: how many equally likely birthdays there are (365 on Earth)
    # return the chance, from 0 to 1, that at least two of them share a birthday
    p_unique = 1
    temp = days
    for i in range(people):
        p_unique *= float(temp/days)
        temp -= 1
    return 1-p_unique

