def square_digits(num):
    result = ""
    for ch in str(num):
        result += str(int(ch)**2)
    return int(result)