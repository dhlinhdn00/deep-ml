def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    m, n = len(a), len(a[0])

    result = []

    for j in range(n):
        new = []
        for i in range(m):
            new.append(a[i][j])
        result.append(new)
    return result