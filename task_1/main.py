from typing import Callable

def caching_fibonacci() -> Callable[[int], int]:
    # Створюємо порожній словник
    cache: dict[int, int] = {}
    def fibonacci(n: int) -> int:
        # Базові випадки ряду Фібоначчі
        if n <= 0:
            return 0
        if n == 1:
            return 1
        
        # Якщо число вже обчислене і є в кеші, просто повертаємо його
        if n in cache:
            return cache[n]
        # Якщо числа немає в кеші, обчислюємо його рекурсивно
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        
        # Повертаємо щойно обчислене і збережене значення
        return cache[n]
    
    return fibonacci

#Приклад
if __name__ == "__main__":
    fib = caching_fibonacci()

    print(fib(10))  # Виведе 55
    print(fib(15))  # Виведе 610
    print(fib(20))  # Виведе 6765