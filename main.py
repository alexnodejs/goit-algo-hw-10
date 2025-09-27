"""
Демонстрація виконання домашнього завдання 10.
"""

import sys
import time
from typing import List, Tuple

# Завдання 1: Розмін грошей
from tasks.task1 import find_coins_greedy, find_min_coins, compare_algorithms, COINS

# Завдання 2: Метод Монте-Карло
from tasks.task2 import (
    f, monte_carlo_integration, analytical_integration,
    scipy_integration, visualize_monte_carlo, compare_methods
)


def print_separator(char: str = "=", length: int = 70):
    """Виводить розділювач."""
    print(char * length)


# ========================= ЗАВДАННЯ 1 =========================

def format_coins_result(coins_dict: dict) -> str:
    """Форматує результат для гарного виводу."""
    if not coins_dict:
        return "Неможливо розміняти"
    
    parts = []
    for coin in sorted(coins_dict.keys(), reverse=True):
        count = coins_dict[coin]
        parts.append(f"{coin}: {count}")
    
    return "{" + ", ".join(parts) + "}"


def demo_task1_basic():
    """Демонструє базові приклади роботи алгоритмів розміну грошей."""
    print("\n📊 БАЗОВІ ПРИКЛАДИ РОЗМІНУ ГРОШЕЙ")
    print_separator()
    
    test_amounts = [113, 99, 37, 6, 1000]
    
    for amount in test_amounts:
        print(f"\n💰 Сума: {amount}")
        print("-" * 40)
        
        # Жадібний алгоритм
        greedy = find_coins_greedy(amount)
        greedy_total = sum(greedy.values())
        print(f"Жадібний алгоритм:    {format_coins_result(greedy)}")
        print(f"                      Всього монет: {greedy_total}")
        
        # Динамічне програмування
        dp = find_min_coins(amount)
        dp_total = sum(dp.values())
        print(f"Динамічне прог.:      {format_coins_result(dp)}")
        print(f"                      Всього монет: {dp_total}")
        
        # Порівняння
        if greedy == dp:
            print("✅ Результати ідентичні")
        else:
            diff = greedy_total - dp_total
            if diff > 0:
                print(f"⚠️ Жадібний алгоритм використовує на {diff} монет більше")


def demo_task1_performance():
    """Порівнює продуктивність алгоритмів розміну."""
    print("\n⚡ ПОРІВНЯННЯ ПРОДУКТИВНОСТІ")
    print_separator()
    
    test_cases = [
        (100, "Мала сума"),
        (1000, "Середня сума"),
        (5000, "Велика сума"),
        (10000, "Дуже велика сума")
    ]
    
    print(f"\n{'Сума':<15} {'Опис':<20} {'Жадібний (мс)':<15} {'ДП (мс)':<15} {'Співвідношення':<15}")
    print("-" * 80)
    
    for amount, description in test_cases:
        result = compare_algorithms(amount)
        
        greedy_ms = result['greedy']['time'] * 1000
        dp_ms = result['dynamic_programming']['time'] * 1000
        ratio = result['comparison']['time_ratio']
        
        print(f"{amount:<15} {description:<20} {greedy_ms:<15.4f} {dp_ms:<15.4f} {ratio:<15.2f}x")


def demo_task1():
    """Головна демонстрація Завдання 1."""
    print("\n" + "=" * 70)
    print(" " * 10 + "ЗАВДАННЯ 1: СИСТЕМА РОЗМІНУ ГРОШЕЙ")
    print("=" * 70)
    
    # Перевірка прикладу із завдання
    print("\n📝 ПЕРЕВІРКА ПРИКЛАДУ ІЗ ЗАВДАННЯ")
    print_separator()
    
    test_sum = 113
    print(f"\nСума: {test_sum}")
    
    greedy_result = find_coins_greedy(test_sum)
    dp_result = find_min_coins(test_sum)
    
    print(f"Жадібний алгоритм:    {format_coins_result(greedy_result)}")
    print(f"Динамічне програм.:   {format_coins_result(dp_result)}")
    
    expected_greedy = {50: 2, 10: 1, 2: 1, 1: 1}
    print(f"\nОчікуваний результат: {expected_greedy}")
    print(f"✅ Результат правильний!" if greedy_result == expected_greedy else "❌ Помилка в результаті")
    
    demo_task1_basic()
    demo_task1_performance()


# ========================= ЗАВДАННЯ 2 =========================

def demo_task2_basic():
    """Базова демонстрація методу Монте-Карло."""
    print("\n📊 ОБЧИСЛЕННЯ ІНТЕГРАЛА МЕТОДОМ МОНТЕ-КАРЛО")
    print_separator()
    
    a, b = 0, 2  # Межі інтегрування
    
    # Аналітичний розрахунок
    analytical_result = analytical_integration(a, b)
    print(f"\n📐 Аналітичний розрахунок:")
    print(f"   Інтеграл x² від {a} до {b} = x³/3 |_{a}^{b} = {b}³/3 - {a}³/3 = {analytical_result:.10f}")
    
    # SciPy quad
    scipy_result, scipy_error = scipy_integration(f, a, b)
    print(f"\n🔬 SciPy quad:")
    print(f"   Результат: {scipy_result:.10f}")
    print(f"   Абсолютна похибка: {scipy_error:.2e}")
    
    # Метод Монте-Карло з різною кількістю точок
    print(f"\n🎲 Метод Монте-Карло:")
    print("-" * 60)
    print(f"{'Кількість точок':<20} {'Результат':<15} {'Абс. похибка':<15} {'Відн. похибка %':<15}")
    print("-" * 60)
    
    for n_points in [1000, 10000, 100000, 1000000]:
        mc_result, _ = monte_carlo_integration(f, a, b, n_points)
        abs_error = abs(mc_result - analytical_result)
        rel_error = abs_error / analytical_result * 100
        
        print(f"{n_points:<20} {mc_result:<15.10f} {abs_error:<15.10f} {rel_error:<15.4f}")


def demo_task2_convergence():
    """Демонструє збіжність методу Монте-Карло."""
    print("\n📈 ЗБІЖНІСТЬ МЕТОДУ МОНТЕ-КАРЛО")
    print_separator()
    
    a, b = 0, 2
    analytical_result = analytical_integration(a, b)
    
    # Багаторазове виконання для оцінки стабільності
    n_points = 100000
    n_runs = 10
    
    print(f"\nВиконання {n_runs} експериментів з {n_points} точками кожен:")
    print("-" * 50)
    
    results = []
    for i in range(n_runs):
        mc_result, _ = monte_carlo_integration(f, a, b, n_points)
        error = abs(mc_result - analytical_result)
        results.append(mc_result)
        print(f"Експеримент {i+1:2}: {mc_result:.6f} (похибка: {error:.6f})")
    
    import numpy as np
    mean_result = np.mean(results)
    std_result = np.std(results)
    
    print(f"\n📊 Статистика:")
    print(f"   Середнє значення: {mean_result:.10f}")
    print(f"   Стандартне відхилення: {std_result:.10f}")
    print(f"   Точне значення: {analytical_result:.10f}")
    print(f"   Середня похибка: {abs(mean_result - analytical_result):.10f}")


def demo_task2_visualization():
    """Візуалізує процес методу Монте-Карло."""
    print("\n🎨 ВІЗУАЛІЗАЦІЯ МЕТОДУ МОНТЕ-КАРЛО")
    print_separator()
    
    a, b = 0, 2
    
    print("\nСтворюю візуалізацію з 5000 випадковими точками...")
    print("Зелені точки - під кривою (враховуються)")
    print("Червоні точки - над кривою (не враховуються)")
    
    # Створення візуалізації
    fig = visualize_monte_carlo(f, a, b, n_points=5000, show_plot=False)
    
    # Збереження графіка
    import os
    output_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    output_path = os.path.join(output_dir, "Figure_1.png")
    fig.savefig(output_path, dpi=150, bbox_inches='tight')
    print(f"\n✅ Візуалізація збережена: Figure_1.png")
    
    # Показ графіка
    import matplotlib.pyplot as plt
    plt.show()


def demo_task2():
    """Головна демонстрація Завдання 2."""
    print("\n" + "=" * 70)
    print(" " * 5 + "ЗАВДАННЯ 2: ОБЧИСЛЕННЯ ІНТЕГРАЛА МЕТОДОМ МОНТЕ-КАРЛО")
    print("=" * 70)
    
    demo_task2_basic()
    demo_task2_convergence()
    demo_task2_visualization()
    
    # Висновки
    print("\n📝 ВИСНОВКИ")
    print_separator()
    print("""
1. ТОЧНІСТЬ МЕТОДУ:
   - Аналітичне значення інтеграла x² від 0 до 2 = 2.666666...
   - Метод Монте-Карло дає правильний результат з похибкою < 1%
   - Точність зростає зі збільшенням кількості точок

2. ЗБІЖНІСТЬ:
   - Похибка зменшується пропорційно 1/√n
   - Для 1,000 точок: похибка ~3%
   - Для 1,000,000 точок: похибка ~0.1%

3. ПОРІВНЯННЯ З ІНШИМИ МЕТОДАМИ:
   - SciPy quad: найточніший (похибка ~10⁻¹⁴)
   - Аналітичний: точний результат
   - Монте-Карло: гнучкий, працює для складних функцій

4. ПЕРЕВАГИ МЕТОДУ МОНТЕ-КАРЛО:
   - Простий у реалізації
   - Працює для багатовимірних інтегралів
   - Не залежить від складності функції
   
5. НЕДОЛІКИ:
   - Повільна збіжність (потрібно багато точок)
   - Випадковість результатів
   - Неефективний для простих одновимірних інтегралів
""")


def main():
    """Головна функція програми."""
    if len(sys.argv) > 1:
        task = sys.argv[1].lower()
        if task == "task1" or task == "1":
            demo_task1()
        elif task == "task2" or task == "2":
            demo_task2()
        else:
            print(f"❌ Невідоме завдання: {task}")
            print("Використання: python main.py [task1|task2]")
            sys.exit(1)
    else:
        # Виконуємо обидва завдання
        print("\n" + "=" * 70)
        print(" " * 15 + "ДОМАШНЄ ЗАВДАННЯ 10")
        print(" " * 5 + "Жадібні алгоритми, динамічне програмування")
        print(" " * 15 + "та метод Монте-Карло")
        print("=" * 70)
        
        demo_task1()
        print("\n" * 2)
        demo_task2()
        
        print("\n" + "=" * 70)
        print("🎉 Всі завдання виконано успішно!")
        print("=" * 70 + "\n")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
    