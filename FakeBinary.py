def fake_bin(x):
    uj_string = ""
    for digit in x:
        if int(digit) < 5:
            uj_string += '0'
        else:
            uj_string += '1'
    return uj_string