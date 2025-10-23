#  Задание 3

from random import randint

n = -1
#  Пользователь должен ввести положительное число, если он в ввёл неположительное число, то он должен повторить ввод
while n <= 0:
    n = int(input("Кол-во случайных значений (положительное число): "))
min_max = input("Диапазон случайных значений в формате min-max: ").split('-')
m_side = 1
#  Поиск подходящего размера матрицы и её создание
while m_side * m_side < n:
    m_side += 1
matrix = [[' ' for i in range(m_side)] for j in range(m_side)]

#  Заполнение матрицы случайными числами
c_offset = 0
for row in range(len(matrix)):
    if n == 0:
        break
    for c in range(len(matrix[row])):
        if n == 0:
            break
        matrix[row][c] = randint(int(min_max[0]), int(min_max[1]))
        n -= 1

#  Создание матрицы со сдвигом влево
shift_matrix = matrix.copy()
for row in range(len(matrix)):
    first_element = matrix[row][0]
    for c in range(len(matrix[row]) - 1):
        shift_matrix[row][c] = matrix[row][c + 1]
    shift_matrix[row][len(matrix[row]) - 1] = first_element

#  Вывод матрицы
for row in range(len(shift_matrix)):
    for c in range(len(shift_matrix[row])):
        if shift_matrix[row][c] != ' ':
            print(shift_matrix[row][c], end='\t')
    print()