import math

def distance(a, b):
    result = 0
    for x, y in zip(a, b):
        result += (x - y) ** 2
    return math.sqrt(result)
