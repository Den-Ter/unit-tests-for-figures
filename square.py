def area_square(a):
    '''
    Возвращает площадь квадрата с заданной стороной.

    Параметры:
        a (float): длина стороны квадрата

    Возвращает:
        float: площадь квадрата

    Пример вызова:
        area(5)  # возвращает 25
    '''
    if not isinstance(a, (int, float)):
        raise TypeError('Неправильные данные на вход функции (not float)')
    elif a < 0:
        raise ValueError('Функция может принимать только положительные значения!')
    else:
        return a * a


def perimeter_square(a):
    '''
    Возвращает периметр квадрата с заданной стороной.

    Параметры:
        a (float): длина стороны квадрата

    Возвращает:
        float: периметр квадрата

    Пример вызова:
        perimeter(5)  # возвращает 20
    '''
    if not isinstance(a, (int, float)):
        raise TypeError('Неправильные данные на вход функции (not float)')
    elif a < 0:
        raise ValueError('Функция может принимать только положительные значения!')
    else:
        return 4 * a