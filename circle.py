import math


def area_circle(r):
    '''
    Возвращает площадь круга с заданным радиусом.

    Параметры:
        r (float): радиус круга

    Возвращает:
        float: площадь круга

    Пример вызова:
        area(5)  # возвращает 78.53981633974483
    '''
    if not isinstance(r, (int, float)):
        raise TypeError('Неправильные данные на вход функции (not float)')
    elif r < 0:
        raise ValueError('Функция может принимать только положительные значения!')
    else:
        return math.pi * r * r


def perimeter_circle(r):
    '''
    Возвращает длину окружности с заданным радиусом.

    Параметры:
        r (float): радиус окружности

    Возвращает:
        float: длина окружности

    Пример вызова:
        perimeter(5)  # возвращает 31.41592653589793
    '''
    if not isinstance(r, (int, float)):
        raise TypeError('Неправильные данные на вход функции (not float)')
    elif r < 0:
        raise ValueError('Функция может принимать только положительные значения!')
    else:
        return 2 * math.pi * r