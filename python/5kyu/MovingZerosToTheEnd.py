def move_zeros(lst):
    zero_count = 0
    j = 0
    for i in range(len(lst)):
        if lst[i] != 0:
            lst[j] = lst[i]
            j += 1
        else:
            zero_count += 1
    for i in range(len(lst) - zero_count, len(lst)):
        lst[i] = 0
    return lst