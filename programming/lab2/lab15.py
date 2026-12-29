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



with open("Matrix.txt", "w") as tablet:
    for m in mat_for_math:
        for row in m:
            t = " ".join(map(str, row))
            tablet.write(t)
            tablet.write("\n")
        tablet.write("\n")

all_mat = []
currr = []
with open("Matrix.txt", "r") as tablet:
    # print(tablet)

    for line in tablet:
        if line.strip():
            row = list((map(int, line.split())))
            currr.append(row)
        else:
            all_mat.append(currr)
            currr = []

print(all_mat)

sum_of_all = 0
for i in all_mat:
    for l in i:
        sum_of_all = sum_of_all + sum(l)

with open("Answer.txt", "w") as tablet:
    tablet.write(str(sum_of_all))

    