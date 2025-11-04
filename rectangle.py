def area_rectangle(a, b):
    '''
    Возвращает площадь квадрата с заданной стороной.

    Параметры:
        a (float): длина стороны прямоугольника
        b (float): длина стороны прямоугольника

    Возвращает:
        float: площадь прямоугольника

    Пример вызова:
        area(5, 10)  # возвращает 50
    '''
    if not all(isinstance(x, (int, float)) for x in (a, b)):
        raise TypeError('Неправильные данные на вход функции (not float)')
    elif a < 0 or b < 0:
        raise ValueError('Функция может принимать только положительные значения!')
    else:
        return a * b


def perimeter_rectangle(a, b):
    '''
    Возвращает периметр квадрата с заданной стороной.

    Параметры:
        a (float): длина стороны прямоугольника
        b (float): длина стороны прямоугольника

    Возвращает:
        float: периметр прямоугольника

    Пример вызова:
        perimeter(5, 10)  # возвращает 30
    '''
    if not all(isinstance(x, (int, float)) for x in (a, b)):
        raise TypeError('Неправильные данные на вход функции (not float)')
    elif a < 0 or b < 0:
        raise ValueError('Функция может принимать только положительные значения!')
    else:
        return 2 * (a + b)
