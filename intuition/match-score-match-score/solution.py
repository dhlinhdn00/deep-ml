def match(taste, movie):
    result = 0
    for x, y in zip(taste, movie):
        result += x*y
    return result
