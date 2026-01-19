def find_min_max(arr):
    """
    Знаходить мінімальний та максимальний елементи в масиві за допомогою методу "розділяй і володарюй".
    Параметри:
    arr (list): Масив чисел довільної довжини.
    Повертає:
    tuple: Кортеж (мінімум, максимум).
    """
    if len(arr) == 0:
        raise ValueError("Масив не може бути порожнім")
    
    if len(arr) == 1:
        return arr[0], arr[0]
    
    if len(arr) == 2:
        return (arr[0], arr[1]) if arr[0] < arr[1] else (arr[1], arr[0])
    
    # Розділяємо масив на дві половини
    mid = len(arr) // 2
    left_min, left_max = find_min_max(arr[:mid])
    right_min, right_max = find_min_max(arr[mid:])
    
    # Поєднуємо результати
    overall_min = min(left_min, right_min)
    overall_max = max(left_max, right_max)
    
    return overall_min, overall_max

# Приклад використання
if __name__ == "__main__":
    test_array = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
    min_val, max_val = find_min_max(test_array)
    print(f"Мінімум: {min_val}, Максимум: {max_val}")

"""
python task_1.py
Мінімум: 1, Максимум: 9
"""