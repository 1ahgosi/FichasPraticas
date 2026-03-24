def eh_triangular(num):

    if num < 1:
        return False

    n = 1
    triangular = 1  # T1 = 1
    while triangular < num:
        n += 1
        triangular = n * (n + 1) // 2

    return triangular == num


# Exemplos de teste
print(eh_triangular(6))   # True
print(eh_triangular(10))  # True
print(eh_triangular(7))   # False
print(eh_triangular(15))  # True
print(eh_triangular(21))  # True
