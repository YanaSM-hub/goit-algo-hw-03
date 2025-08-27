import random
def get_numbers_ticket(min_num: int, max_num: int, quantity: int) ->list:
    if (
        min_num < 1 or
        max_num > 1000 or
        min_num >= max_num or
        quantity <= 0 or quantity > (max_num-min_num +1)
    ):
        return[] # Якщо параметри некоректні
# Генеруємо унікальні випадкові числа
    numbers = random.sample(range(min_num, max_num + 1), quantity)

    # Повертаємо відсортований список
    return sorted(numbers)


# приклади виклику
print(get_numbers_ticket(1, 49, 6)) 