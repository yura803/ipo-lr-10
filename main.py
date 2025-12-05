# Вариант: [Ваша фамилия]

from collision import (
    isCorrectRect,
    isCollisionRect,
    intersectionAreaRect,
    intersectionAreaMultiRect,
    RectCorrectError
)

def get_rect_input(rect_num):
    """Функция ввода прямоугольника с проверкой"""
    while True:
        try:
            print(f"\n--- Ввод прямоугольника {rect_num} ---")
            x1 = float(input("Введите x левого нижнего угла: "))
            y1 = float(input("Введите y левого нижнего угла: "))
            x2 = float(input("Введите x правого верхнего угла: "))
            y2 = float(input("Введите y правого верхнего угла: "))
            
            rect = [(x1, y1), (x2, y2)]
            
            if not isCorrectRect(rect):
                print("Ошибка: координаты некорректны (x1 < x2 и y1 < y2)!")
                continue
                
            return rect
            
        except ValueError:
            print("Ошибка: введите числовые значения!")

def main():
    """Основная функция программы"""
    print("=== РАБОТА С ПРЯМОУГОЛЬНИКАМИ ===\n")
    
    # Пример 1: Проверка корректности прямоугольника
    print("1. Проверка корректности прямоугольника:")
    rect1 = [(1, 1), (4, 5)]
    rect2 = [(5, 5), (1, 1)]
    
    print(f"Прямоугольник {rect1}: {isCorrectRect(rect1)}")
    print(f"Прямоугольник {rect2}: {isCorrectRect(rect2)}")
    
    # Пример 2: Ввод от пользователя
    print("\n2. Ввод прямоугольников от пользователя:")
    
    user_rect1 = get_rect_input(1)
    user_rect2 = get_rect_input(2)
    
    # Проверка пересечения
    try:
        collision = isCollisionRect(user_rect1, user_rect2)
        print(f"\nПрямоугольники пересекаются: {collision}")
        
        if collision:
            area = intersectionAreaRect(user_rect1, user_rect2)
            print(f"Площадь пересечения: {area:.2f}")
        else:
            print("Площадь пересечения: 0")
            
    except RectCorrectError as e:
        print(f"Ошибка: {e}")
    
    # Пример 3: Работа с несколькими прямоугольниками
    print("\n3. Работа с несколькими прямоугольниками:")
    
    rectangles = [
        [(-3, 1), (9, 10)],
        [(-7, 0), (13, 12)],
        [(0, 0), (5, 5)],
        [(2, 2), (7, 7)]
    ]
    
    print("Прямоугольники:")
    for i, rect in enumerate(rectangles, 1):
        print(f"  {i}: {rect}")
    
    try:
        multi_area = intersectionAreaMultiRect(rectangles)
        print(f"Уникальная площадь пересечения всех прямоугольников: {multi_area:.2f}")
    except RectCorrectError as e:
        print(f"Ошибка: {e}")
    
    # Пример 4: Демонстрация ошибок
    print("\n4. Демонстрация обработки ошибок:")
    
    bad_rectangles = [
        [(-3, 1), (9, 10)],
        [(3, 17), (13, 1)]  # Некорректный
    ]
    
    try:
        result = intersectionAreaMultiRect(bad_rectangles)
    except RectCorrectError as e:
        print(f"Поймана ошибка: {e}")

if __name__ == "__main__":
    main()