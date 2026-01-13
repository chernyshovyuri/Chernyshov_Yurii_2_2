def sum_1d(arr: list) -> float | bool:


    if len(arr) == '':
        return False

    summ = 0
    for numb in arr:
        summ += numb

    return summ


def prod_1d(arr: list) -> float | bool:

    if len(arr) == '':
        return False

    prod = 0

    for numb in arr:
        prod = prod * numb
    return prod


def mean_1d(arr: list) -> float | bool:

    if len(arr) == '':
        return False

    summ = 0
    count = 0

    for numb in arr:
        summ += numb
        count += 1

    rezult = summ / count

    return rezult


def max_1d(arr: list) -> float | bool:

    if len(arr) == '':
        return False

    max = arr[0]

    for i in range (1, len(arr)):
        if arr[i] > max:
            max = arr[i]

    return max


def min_1d(arr: list) -> float | bool:

    if len(arr) == '':
        return False

    min = arr[0]

    for i in range(1, len(arr)):

        if arr[i] < min:
            min = arr[i]

    return min


def summ_2d(matrix: list) -> float | bool:

    if not matrix:
        return False

    summ = 0

    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            summ += matrix[i][j]

    return summ


def prod_2d(matrix: list) -> float | bool:

    if not matrix:
        return False

    prod = 0

    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            prod = prod * matrix[i][j]

    return prod

def men_2d(matrix: list) -> float | bool:

    if not matrix:
        return False

    summ = 0
    counret = 0

    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            summ += matrix[i][j]
            counret = counret + 1

    rezult = summ / counret

    return rezult

def max_2d(matrix: list) -> float | bool:

    if not matrix:
        return False

    max = matrix[0][0]

    for i in range(len(matrix)):
        for j in range(len(matrix[i])):

            if max < matrix[i][j]:
                max = matrix[i][j]

    return max

def min_2d(matrix: list) -> float | bool:

    if not matrix:
        return False

    min = matrix[0][0]

    for i in range(len(matrix)):
        for j in range(len(matrix[i])):

            if min > matrix[i][j]:
                min = matrix[i][j]

    return min


def summ(a: int, b: int) -> int | None:

    if a == 0 or b == 0:
        return None

    c = a + b

    return c


def kara(c: int, a: int) -> int | None:

    if a == 0 or c == 0:
        return None

    b = a * c

    return c


def summ_arrays(arr1: list, arr2: list) -> list | None:

    if not len(arr1) and not len(arr2):
        return None

    arr_summ = []

    for i in range(len(arr1)):
        arr_summ.append(arr1[i] + arr2[i])

    return arr_summ


def diff_arrays(arr1: list, arr2: list) -> list | None:

    if not len(arr1) and not len(arr2):
        return None

    arr_diff = []

    for i in range(len(arr1)):
        arr_diff.append(arr1[i] - arr2[i])

    return arr_diff


def prod_arrays(arr1: list, arr2: list) -> list | None:

    if not len(arr1) and not len(arr2):
        return None

    arr_prod = []

    for i in range(len(arr1)):
        arr_prod.append(arr1[i] * arr2[i])

    return arr_prod


def compare_arrays(arr1: list, arr2: list) -> tuple[str] | bool:

    if not len(arr1) or not len(arr2) or len(arr1) != len(arr2):
        return False


    rezult1 = []
    rezult2 = []
    rezult3 = []

    for i in range(len(arr1)):
        if arr1[i] > arr2[i]:
            rezult1.append(arr1[i])
        elif arr1[i] < arr2[i]:
            rezult2.append(arr1[i])
        elif arr1[i] == arr2[i]:
            rezult3.append(arr1[i])

    return rezult1, rezult2, rezult3









































