import random



try:
    with open('Matrix.txt') as fin:
        print(fin.readline())
except FileNotFoundError:
    print('Не удается найти файл')
except PermissionError:
    print('Нет разрешения доступа')
except:
    print('Произошла какая-то ошибка')






def CreateMatrix():
    row = random.randint(2, 6)
    column = random.randint(2, 6)
    mat = [[random.randint(1, 9) for _ in range(row)] for _ in range(column)]
    return mat

mat_first = CreateMatrix()
mat_second = CreateMatrix()
mat_third = CreateMatrix()

mat_for_math = [mat_first, mat_second, mat_third]
