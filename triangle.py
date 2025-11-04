def area_triangle(a, h):
    '''
    Возвращает площадь квадрата с заданной стороной.

    Параметры:
        a (float): длина стороны треугольника
        h (float): длина высоты треугольника

    Возвращает:
        float: площадь треугольника

    Пример вызова:
        area(5, 10)  # возвращает 25
    '''
    if not all(isinstance(x, (int, float)) for x in (a, h)):
        raise TypeError('Неправильные данные на вход функции (not float)')
    elif a < 0 or h < 0:
        raise ValueError('Функция может принимать только положительные значения!')
    else:
        return a * h / 2




def perimeter_triangle(a, b, c):
    '''
    Возвращает периметр квадрата с заданной стороной.

    Параметры:
        a (float): длина стороны треугольника
        b (float): длина стороны треугольника
        c (float): длина стороны треугольника

    Возвращает:
        float: периметр треугольника

    Пример вызова:
        perimeter(5, 10, 5)  # возвращает 20
    '''
    if not all(isinstance(x, (int, float)) for x in (a, b, c)):
        raise TypeError('Неправильные данные на вход функции (not float)')
    elif a < 0 or b < 0 or c < 0:
        raise ValueError('Функция может принимать только положительные значения!')
    else:
        return a + b + c


