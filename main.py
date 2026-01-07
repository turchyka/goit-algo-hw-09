import timeit

# Реалізація жадібного алгоритму
def find_coins_greedy(amount):
    coins = [50, 25, 10, 5, 2, 1]
    result = {}

    for coin in coins:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount -= coin * count

    return result


# Реалізація динамічного програмування
def find_min_coins(amount):
    coins = [50, 25, 10, 5, 2, 1]

    dp = [float('inf')] * (amount + 1)
    dp[0] = 0

    coin_used = [-1] * (amount + 1)

    for coin in coins:
        for i in range(coin, amount + 1):
            if dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                coin_used[i] = coin

    result = {}
    current = amount

    while current > 0:
        coin = coin_used[current]
        result[coin] = result.get(coin, 0) + 1
        current -= coin

    return result


# --- Приклад використання ---
amount = 113

print("Жадібний алгоритм:", find_coins_greedy(amount))
print("Динамічне програмування:", find_min_coins(amount))


# --- Вимірювання часу виконання ---
iterations = 1000

greedy_time = timeit.timeit(
    lambda: find_coins_greedy(amount),
    number=iterations
)

dp_time = timeit.timeit(
    lambda: find_min_coins(amount),
    number=iterations
)

print(f"сумма: = {amount}")
print(f"Час роботи жадібного алгоритму: {greedy_time:.6f} секунд")
print(f"Час роботи динамічного програмування: {dp_time:.6f} секунд  ")
