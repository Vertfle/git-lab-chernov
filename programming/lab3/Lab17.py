



def thing_17_1(text, mod = 1000):
    """
    text - строка
    mod - остаток от деления, по умолчанию 1000

    ord() - выдаёт номер символа в кодировке
    """

    numberhash = 0
    for i in text:
        numberhash += ord(i)
    return numberhash % mod
# print(thing_17_1("fbdfdwsdsafadasfasdfasdfsadfsasdfasfasfasf"))


def thing_17_2(*args):
    """
    *args - собирает списки в кортеж

    list - преобразует всё в список

    for i in range(n - 1)... - сортирует элементы пузырьком
    """
    listnumber = list(args)
    n = len(args)

    for i in range(n - 1):
        for x in range(n - 1 - i):

            sum_now = sum(listnumber[x])

            sum_next = sum(listnumber[x + 1])

            if sum_now > sum_next:
                listnumber[x], listnumber[x + 1] = listnumber[x + 1], listnumber[x]

    # return(listnumber)

    final = [x for i in listnumber for x in i]
    return(final)

# print(thing_17_2([5, 6], [1, 3], [1, 1], [9, 9]))
        


def thing_17_3(matrix):
    """
    matrix - матрица или двумерный список

    diagonalthings - собирает элементы главной диагонали
    """
    diagonalthings = [matrix[i][i] for i in range(len(matrix))]
    return diagonalthings

print(thing_17_3([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))