def find_it(seq):
    counts = {}
    
    for i in seq:
        if i in counts:
            counts[i] += 1
        else:
            counts[i] = 1
    
    # Find the integer with an odd frequency
    for i in counts:
        if counts[i] % 2 == 1:
            return i    
    return None