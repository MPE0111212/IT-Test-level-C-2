#  Работу уровня C выполнял Ярморкин Тимофей из группы ИИ-72
#  Задание 1

m_size = 0
#  Пользователь должен ввести число больше двух, иначе треугольник нарисовать невозможно
while m_size < 2:
    m_size = int(input("Размер треугольника (>1): "))
border = input("Символ, из которого будет нарисован треугольник: ")
bg = input("Символ, которым будет заполнен фон: ")
matrix = [[bg for i in range(m_size * 2 - 1)] for j in range(m_size)]

#  Создание 1-й строны
pos = [m_size - 1, 0]
while pos[0] > 0:
    matrix[pos[0]][pos[1]] = border
    pos[0] -= 1
    pos[1] += 1

#  Создание 2-й строны
while pos[0] < m_size - 1:
    matrix[pos[0]][pos[1]] = border
    pos[0] += 1
    pos[1] += 1

#  Создание 3-й строны
while pos[1] > 0:
    matrix[pos[0]][pos[1]] = border
    pos[1] -= 1

#  Вывод матрицы
for row in matrix:
    for c in row:
        print(c, end=' ')
    print()
