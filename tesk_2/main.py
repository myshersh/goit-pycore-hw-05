import re
from typing import Callable, Generator

def generator_numbers(text: str) -> Generator[float, None, None]:

    # Шаблон регулярного виразу для пошуку дійсних чисел:
    # \b         - межа слова, щоб число було відокремленим
    # \d+        - одна або більше цифр (ціла частина)
    # (?:\.\d+)? - необов'язкова дробова частина (крапка і цифри після неї)
    # \b         - межа слова наприкінці числа
    pattern = r'\b\d+(?:\.\d+)?\b'
    
    # re.finditer() знаходить всі збіги в тексті та повертає ітератор.
    for match in re.finditer(pattern, text):
        # Отримуємо знайдений рядок (match.group()), перетворюємо на float і повертаємо за допомогою yield для створення генератора.
        yield float(match.group())


def sum_profit(text: str, func: Callable) -> float:

    # Викликаємо передану функцію, щоб отримати генератор чисел
    numbers_generator = func(text)
    
    # Вбудована функція sum() ідеально працює з генераторами, послідовно витягуючи з них значення і підсумовуючи їх.
    return sum(numbers_generator)


#Прикад:
if __name__ == "__main__":
    text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
    
    total_income = sum_profit(text, generator_numbers)
    
    print(f"Загальний дохід: {total_income}")
