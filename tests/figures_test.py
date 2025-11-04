from unittest import TestCase, main
import circle, rectangle, square, triangle

class FiguresTest(TestCase):
    def test_1_perimeter_circle(self):
        self.assertEqual(round(circle.perimeter_circle(12), 7), 75.3982237)
    def test_2_perimeter_circle(self):
        self.assertEqual(round(circle.perimeter_circle(15), 7), 94.2477796)
    def test_3_perimeter_circle(self):
        self.assertEqual(round(circle.perimeter_circle(0), 7), 0)
    def test_1_area_circle(self):
        self.assertEqual(round(circle.area_circle(0), 7), 0)
    def test_2_area_circle(self):
        self.assertEqual(round(circle.area_circle(5), 7), 78.5398163)
    def test_3_area_circle(self):
        self.assertEqual(round(circle.area_circle(100), 7), 31415.9265359)

    def test_1_perimeter_rectangle(self):
        self.assertEqual(round(rectangle.perimeter_rectangle(12, 5), 7), 34.0)
    def test_2_perimeter_rectangle(self):
        self.assertEqual(round(rectangle.perimeter_rectangle(15, 8), 7), 46.0)
    def test_3_perimeter_rectangle(self):
        self.assertEqual(round(rectangle.perimeter_rectangle(10, 10), 7), 40.0)
    def test_1_area_rectangle(self):
        self.assertEqual(round(rectangle.area_rectangle(0, 10), 7), 0.0)
    def test_2_area_rectangle(self):
        self.assertEqual(round(rectangle.area_rectangle(5, 6), 7), 30.0)
    def test_3_area_rectangle(self):
        self.assertEqual(round(rectangle.area_rectangle(100, 100), 7), 10000.0)

    def test_1_perimeter_square(self):
        self.assertEqual(round(square.perimeter_square(12), 7), 48.0)
    def test_2_perimeter_square(self):
        self.assertEqual(round(square.perimeter_square(15), 7), 60.0)
    def test_3_perimeter_square(self):
        self.assertEqual(round(square.perimeter_square(10), 7), 40.0)
    def test_1_area_square(self):
        self.assertEqual(round(square.area_square(0), 7), 0.0)
    def test_2_area_square(self):
        self.assertEqual(round(square.area_square(5), 7), 25.0)
    def test_3_area_square(self):
        self.assertEqual(round(square.area_square(100), 7), 10000.0)

    def test_1_perimeter_triangle(self):
        self.assertEqual(round(triangle.perimeter_triangle(3, 4, 5), 7), 12.0)
    def test_2_perimeter_triangle(self):
        self.assertEqual(round(triangle.perimeter_triangle(15, 8, 9), 7), 32.0)
    def test_3_perimeter_triangle(self):
        self.assertEqual(round(triangle.perimeter_triangle(10, 10, 5), 7), 25.0)
    def test_1_area_triangle(self):
        self.assertEqual(round(triangle.area_triangle(5, 10), 7), 25.0)
    def test_2_area_triangle(self):
        self.assertEqual(round(triangle.area_triangle(5, 5), 7), 12.5)
    def test_3_area_triangle(self):
        self.assertEqual(round(triangle.area_triangle(1, 100), 7), 50.0)

    def test_1_incorrect_data_circle_perimeter(self):
        with self.assertRaises(TypeError) as e:
            circle.perimeter_circle('a')
        self.assertEqual('Неправильные данные на вход функции (not float)', e.exception.args[0])
    def test_2_incorrect_data_circle_perimeter(self):
        with self.assertRaises(ValueError) as e:
            circle.perimeter_circle(-100)
        self.assertEqual('Функция может принимать только положительные значения!', e.exception.args[0])
    def test_1_incorrect_data_circle_area(self):
        with self.assertRaises(TypeError) as e:
            circle.area_circle('b')
        self.assertEqual('Неправильные данные на вход функции (not float)', e.exception.args[0])
    def test_2_incorrect_data_circle_area(self):
        with self.assertRaises(ValueError) as e:
            circle.area_circle(-1010)
        self.assertEqual('Функция может принимать только положительные значения!', e.exception.args[0])

    def test_1_incorrect_data_rectangle_perimeter(self):
        with self.assertRaises(TypeError) as e:
            rectangle.perimeter_rectangle('a', 'b')
        self.assertEqual('Неправильные данные на вход функции (not float)', e.exception.args[0])
    def test_2_incorrect_data_rectangle_perimeter(self):
        with self.assertRaises(TypeError) as e:
            rectangle.perimeter_rectangle(1, 'b')
        self.assertEqual('Неправильные данные на вход функции (not float)', e.exception.args[0])
    def test_3_incorrect_data_rectangle_perimeter(self):
        with self.assertRaises(TypeError) as e:
            rectangle.perimeter_rectangle('a', 10)
        self.assertEqual('Неправильные данные на вход функции (not float)', e.exception.args[0])
    def test_4_incorrect_data_rectangle_perimeter(self):
        with self.assertRaises(ValueError) as e:
            rectangle.perimeter_rectangle(-10, 10)
        self.assertEqual('Функция может принимать только положительные значения!', e.exception.args[0])
    def test_5_incorrect_data_rectangle_perimeter(self):
        with self.assertRaises(ValueError) as e:
            rectangle.perimeter_rectangle(10, -1000000)
        self.assertEqual('Функция может принимать только положительные значения!', e.exception.args[0])
    def test_6_incorrect_data_rectangle_perimeter(self):
        with self.assertRaises(ValueError) as e:
            rectangle.perimeter_rectangle(-10342534342, -10349234324234)
        self.assertEqual('Функция может принимать только положительные значения!', e.exception.args[0])
    def test_1_incorrect_data_rectangle_area(self):
        with self.assertRaises(TypeError) as e:
            rectangle.area_rectangle('adcd', 'cdcd')
        self.assertEqual('Неправильные данные на вход функции (not float)', e.exception.args[0])
    def test_2_incorrect_data_rectangle_area(self):
        with self.assertRaises(TypeError) as e:
            rectangle.area_rectangle(1, 'aaa')
        self.assertEqual('Неправильные данные на вход функции (not float)', e.exception.args[0])
    def test_3_incorrect_data_rectangle_area(self):
        with self.assertRaises(TypeError) as e:
            rectangle.area_rectangle('ccc', 89)
        self.assertEqual('Неправильные данные на вход функции (not float)', e.exception.args[0])
    def test_4_incorrect_data_rectangle_area(self):
        with self.assertRaises(ValueError) as e:
            rectangle.area_rectangle(-1021031901, 89)
        self.assertEqual('Функция может принимать только положительные значения!', e.exception.args[0])
    def test_5_incorrect_data_rectangle_area(self):
        with self.assertRaises(ValueError) as e:
            rectangle.area_rectangle(32462321525215, -12524523489)
        self.assertEqual('Функция может принимать только положительные значения!', e.exception.args[0])
    def test_6_incorrect_data_rectangle_area(self):
        with self.assertRaises(ValueError) as e:
            rectangle.area_rectangle(-1245726521645612524, -21427427364796239746372467964)
        self.assertEqual('Функция может принимать только положительные значения!', e.exception.args[0])

    def test_1_incorrect_data_square_perimeter(self):
        with self.assertRaises(TypeError) as e:
            square.perimeter_square('aaa')
        self.assertEqual('Неправильные данные на вход функции (not float)', e.exception.args[0])
    def test_2_incorrect_data_square_perimeter(self):
        with self.assertRaises(ValueError) as e:
            square.perimeter_square(-12636217357812538215315278)
        self.assertEqual('Функция может принимать только положительные значения!', e.exception.args[0])
    def test_1_incorrect_data_square_area(self):
        with self.assertRaises(TypeError) as e:
            square.area_square('bbb')
        self.assertEqual('Неправильные данные на вход функции (not float)', e.exception.args[0])
    def test_2_incorrect_data_square_area(self):
        with self.assertRaises(ValueError) as e:
            square.area_square(-237487238)
        self.assertEqual('Функция может принимать только положительные значения!', e.exception.args[0])

    def test_1_incorrect_data_triangle_perimeter(self):
        with self.assertRaises(TypeError) as e:
            triangle.perimeter_triangle('a', 'b', 'c')
        self.assertEqual('Неправильные данные на вход функции (not float)', e.exception.args[0])
    def test_2_incorrect_data_triangle_perimeter(self):
        with self.assertRaises(TypeError) as e:
            triangle.perimeter_triangle('a', 1, 10)
        self.assertEqual('Неправильные данные на вход функции (not float)', e.exception.args[0])
    def test_3_incorrect_data_triangle_perimeter(self):
        with self.assertRaises(TypeError) as e:
            triangle.perimeter_triangle(100, 'b', 999)
        self.assertEqual('Неправильные данные на вход функции (not float)', e.exception.args[0])
    def test_4_incorrect_data_triangle_perimeter(self):
        with self.assertRaises(TypeError) as e:
            triangle.perimeter_triangle(100, 9292, 'c')
        self.assertEqual('Неправильные данные на вход функции (not float)', e.exception.args[0])
    def test_5_incorrect_data_triangle_perimeter(self):
        with self.assertRaises(ValueError) as e:
            triangle.perimeter_triangle(-1232, 123123, 1231433)
        self.assertEqual('Функция может принимать только положительные значения!', e.exception.args[0])
    def test_6_incorrect_data_triangle_perimeter(self):
        with self.assertRaises(ValueError) as e:
            triangle.perimeter_triangle(1223432, -12312324233, 123143433)
        self.assertEqual('Функция может принимать только положительные значения!', e.exception.args[0])
    def test_7_incorrect_data_triangle_perimeter(self):
        with self.assertRaises(ValueError) as e:
            triangle.perimeter_triangle(1234234232, 12312423423, -123143433)
        self.assertEqual('Функция может принимать только положительные значения!', e.exception.args[0])
    def test_8_incorrect_data_triangle_perimeter(self):
        with self.assertRaises(ValueError) as e:
            triangle.perimeter_triangle(-1232, -234234123123, -35341231433)
        self.assertEqual('Функция может принимать только положительные значения!', e.exception.args[0])
    def test_9_incorrect_data_triangle_perimeter(self):
        with self.assertRaises(ValueError) as e:
            triangle.perimeter_triangle(-1232, 123123, -1231433)
        self.assertEqual('Функция может принимать только положительные значения!', e.exception.args[0])
    def test_10_incorrect_data_triangle_perimeter(self):
        with self.assertRaises(ValueError) as e:
            triangle.perimeter_triangle(1232, -63475, -53462)
        self.assertEqual('Функция может принимать только положительные значения!', e.exception.args[0])
    def test_1_incorrect_data_triangle_area(self):
        with self.assertRaises(TypeError) as e:
            triangle.area_triangle('aaa', 'bbb')
        self.assertEqual('Неправильные данные на вход функции (not float)', e.exception.args[0])
    def test_2_incorrect_data_triangle_area(self):
        with self.assertRaises(TypeError) as e:
            triangle.area_triangle('aaaaa', 10)
        self.assertEqual('Неправильные данные на вход функции (not float)', e.exception.args[0])
    def test_3_incorrect_data_triangle_area(self):
        with self.assertRaises(TypeError) as e:
            triangle.area_triangle(100, 'ccc')
        self.assertEqual('Неправильные данные на вход функции (not float)', e.exception.args[0])
    def test_4_incorrect_data_triangle_area(self):
        with self.assertRaises(ValueError) as e:
            triangle.area_triangle(-23547236476234126343284, 23467324732)
        self.assertEqual('Функция может принимать только положительные значения!', e.exception.args[0])
    def test_5_incorrect_data_triangle_area(self):
        with self.assertRaises(ValueError) as e:
            triangle.area_triangle(2354724126343284, -34234234324)
        self.assertEqual('Функция может принимать только положительные значения!', e.exception.args[0])
    def test_6_incorrect_data_triangle_area(self):
        with self.assertRaises(ValueError) as e:
            triangle.area_triangle(-2342342, -548682684)
        self.assertEqual('Функция может принимать только положительные значения!', e.exception.args[0])



if __name__ == '__main__':
    main()