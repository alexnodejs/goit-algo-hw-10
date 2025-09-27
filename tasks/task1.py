"""
Модуль для розв'язання задачі про розмін грошей.
Містить реалізації жадібного алгоритму та динамічного програмування.
"""

from typing import Dict


# Доступні номінали монет
COINS = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount: int) -> Dict[int, int]:
    """
    Жадібний алгоритм для знаходження розбиття суми на монети.
    
    Алгоритм вибирає максимально можливу кількість монет найбільшого
    номіналу, потім переходить до наступного номіналу.
    
    Args:
        amount: Сума для розміну
        
    Returns:
        Словник з номіналами монет та їх кількістю
        
    Складність:
        Часова: O(n), де n - кількість номіналів монет
        Просторова: O(n)
    """
    if amount <= 0:
        return {}
    
    result = {}
    remaining = amount
    
    # Жадібний підхід: беремо максимально можливу кількість монет
    # починаючи з найбільшого номіналу
    for coin in sorted(COINS, reverse=True):
        if remaining >= coin:
            count = remaining // coin
            result[coin] = count
            remaining -= coin * count
            
        if remaining == 0:
            break
    
    return result


def find_min_coins(amount: int) -> Dict[int, int]:
    """
    Динамічне програмування для знаходження мінімальної кількості монет.
    
    Використовує підхід "знизу вгору" для знаходження оптимального рішення
    для кожної суми від 0 до цільової.
    
    Args:
        amount: Сума для розміну
        
    Returns:
        Словник з номіналами монет та їх кількістю для мінімального рішення
        
    Складність:
        Часова: O(amount * n), де n - кількість номіналів монет
        Просторова: O(amount)
    """
    if amount <= 0:
        return {}
    
    # dp[i] = мінімальна кількість монет для суми i
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    # parent[i] = номінал монети, використаної для отримання суми i
    parent = [-1] * (amount + 1)
    
    # Заповнюємо таблицю динамічного програмування
    for current_sum in range(1, amount + 1):
        for coin in COINS:
            if coin <= current_sum and dp[current_sum - coin] != float('inf'):
                if dp[current_sum - coin] + 1 < dp[current_sum]:
                    dp[current_sum] = dp[current_sum - coin] + 1
                    parent[current_sum] = coin
    
    # Якщо неможливо скласти суму
    if dp[amount] == float('inf'):
        return {}
    
    # Відновлюємо рішення
    result = {}
    current = amount
    
    while current > 0 and parent[current] != -1:
        coin = parent[current]
        result[coin] = result.get(coin, 0) + 1
        current -= coin
    
    return result


def compare_algorithms(amount: int) -> Dict:
    """
    Порівнює результати жадібного алгоритму та динамічного програмування.
    
    Args:
        amount: Сума для розміну
        
    Returns:
        Словник з результатами обох алгоритмів та порівнянням
    """
    import time
    
    # Жадібний алгоритм
    start_time = time.perf_counter()
    greedy_result = find_coins_greedy(amount)
    greedy_time = time.perf_counter() - start_time
    greedy_coins_count = sum(greedy_result.values())
    
    # Динамічне програмування
    start_time = time.perf_counter()
    dp_result = find_min_coins(amount)
    dp_time = time.perf_counter() - start_time
    dp_coins_count = sum(dp_result.values())
    
    return {
        'amount': amount,
        'greedy': {
            'coins': greedy_result,
            'total_coins': greedy_coins_count,
            'time': greedy_time
        },
        'dynamic_programming': {
            'coins': dp_result,
            'total_coins': dp_coins_count,
            'time': dp_time
        },
        'comparison': {
            'same_result': greedy_result == dp_result,
            'coins_difference': greedy_coins_count - dp_coins_count,
            'time_ratio': greedy_time / dp_time if dp_time > 0 else 0
        }
    }
    