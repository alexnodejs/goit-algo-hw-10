"""
Модуль для обчислення інтеграла функції методом Монте-Карло.
"""

import numpy as np
import matplotlib.pyplot as plt
import scipy.integrate as spi
from typing import Callable, Tuple, Dict, Optional


def f(x: float) -> float:
    """
    Функція для інтегрування: f(x) = x^2.
    
    Args:
        x: Значення аргументу
        
    Returns:
        Значення функції в точці x
    """
    return x ** 2


def monte_carlo_integration(
    func: Callable[[float], float],
    a: float,
    b: float,
    n_points: int = 100000
) -> Tuple[float, float]:
    """
    Обчислює визначений інтеграл функції методом Монте-Карло.
    
    Метод генерує випадкові точки в прямокутнику, що охоплює область
    під кривою, і підраховує частку точок, що потрапили під криву.
    
    Args:
        func: Функція для інтегрування
        a: Нижня межа інтегрування
        b: Верхня межа інтегрування
        n_points: Кількість випадкових точок (більше = точніше)
        
    Returns:
        Кортеж (результат інтегрування, відносна похибка)
    """
    # Знаходимо максимальне значення функції на інтервалі
    x_range = np.linspace(a, b, 1000)
    y_max = np.max(func(x_range))
    
    # Генеруємо випадкові точки
    x_random = np.random.uniform(a, b, n_points)
    y_random = np.random.uniform(0, y_max, n_points)
    
    # Обчислюємо значення функції в випадкових точках x
    y_func = func(x_random)
    
    # Підраховуємо точки під кривою
    points_under_curve = np.sum(y_random <= y_func)
    
    # Обчислюємо площу
    rectangle_area = (b - a) * y_max
    integral = rectangle_area * (points_under_curve / n_points)
    
    # Оцінка відносної похибки (на основі стандартного відхилення)
    relative_error = 1.0 / np.sqrt(n_points)
    
    return integral, relative_error


def analytical_integration(a: float, b: float) -> float:
    """
    Обчислює аналітичне значення інтеграла для f(x) = x^2.
    
    Інтеграл від x^2 = x^3/3
    
    Args:
        a: Нижня межа інтегрування
        b: Верхня межа інтегрування
        
    Returns:
        Точне значення інтеграла
    """
    return (b**3 / 3) - (a**3 / 3)


def scipy_integration(
    func: Callable[[float], float],
    a: float,
    b: float
) -> Tuple[float, float]:
    """
    Обчислює інтеграл за допомогою функції quad з scipy.
    
    Args:
        func: Функція для інтегрування
        a: Нижня межа інтегрування
        b: Верхня межа інтегрування
        
    Returns:
        Кортеж (результат інтегрування, абсолютна похибка)
    """
    result, error = spi.quad(func, a, b)
    return result, error


def visualize_monte_carlo(
    func: Callable[[float], float],
    a: float,
    b: float,
    n_points: int = 5000,
    show_plot: bool = True
) -> Optional[plt.Figure]:
    """
    Візуалізує процес обчислення інтеграла методом Монте-Карло.
    
    Args:
        func: Функція для інтегрування
        a: Нижня межа інтегрування
        b: Верхня межа інтегрування
        n_points: Кількість точок для візуалізації
        show_plot: Чи показувати графік одразу
        
    Returns:
        Об'єкт figure matplotlib
    """
    # Створення діапазону значень для x
    x_plot = np.linspace(-0.5, 2.5, 400)
    y_plot = func(x_plot)
    
    # Знаходимо максимальне значення функції
    x_range = np.linspace(a, b, 1000)
    y_max = np.max(func(x_range))
    
    # Генеруємо випадкові точки
    x_random = np.random.uniform(a, b, n_points)
    y_random = np.random.uniform(0, y_max, n_points)
    y_func = func(x_random)
    
    # Розділяємо точки на ті, що під кривою та над кривою
    under_curve = y_random <= y_func
    above_curve = ~under_curve
    
    # Створення графіка
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Малювання функції
    ax.plot(x_plot, y_plot, 'r', linewidth=2, label=f'f(x) = x²')
    
    # Заповнення області під кривою
    ix = np.linspace(a, b, 100)
    iy = func(ix)
    ax.fill_between(ix, iy, color='gray', alpha=0.3, label='Область інтегрування')
    
    # Малювання випадкових точок
    ax.scatter(x_random[under_curve], y_random[under_curve], 
              color='green', s=1, alpha=0.5, label=f'Під кривою: {np.sum(under_curve)}')
    ax.scatter(x_random[above_curve], y_random[above_curve], 
              color='red', s=1, alpha=0.5, label=f'Над кривою: {np.sum(above_curve)}')
    
    # Налаштування графіка
    ax.set_xlim([-0.5, 2.5])
    ax.set_ylim([0, y_max + 0.5])
    ax.set_xlabel('x', fontsize=12)
    ax.set_ylabel('f(x)', fontsize=12)
    
    # Додавання меж інтегрування
    ax.axvline(x=a, color='gray', linestyle='--', alpha=0.7)
    ax.axvline(x=b, color='gray', linestyle='--', alpha=0.7)
    
    # Заголовок та легенда
    ax.set_title(f'Метод Монте-Карло: обчислення інтеграла f(x) = x² від {a} до {b}', 
                fontsize=14)
    ax.legend(loc='upper left')
    ax.grid(True, alpha=0.3)
    
    if show_plot:
        plt.show()
    
    return fig


def compare_methods(
    func: Callable[[float], float],
    a: float,
    b: float,
    monte_carlo_samples: list = None
) -> Dict:
    """
    Порівнює різні методи обчислення інтеграла.
    
    Args:
        func: Функція для інтегрування
        a: Нижня межа інтегрування
        b: Верхня межа інтегрування
        monte_carlo_samples: Список кількостей точок для методу Монте-Карло
        
    Returns:
        Словник з результатами порівняння
    """
    if monte_carlo_samples is None:
        monte_carlo_samples = [1000, 10000, 100000, 1000000]
    
    # Аналітичний розрахунок
    analytical_result = analytical_integration(a, b)
    
    # SciPy quad
    scipy_result, scipy_error = scipy_integration(func, a, b)
    
    # Монте-Карло з різною кількістю точок
    monte_carlo_results = []
    for n_points in monte_carlo_samples:
        mc_result, mc_error = monte_carlo_integration(func, a, b, n_points)
        abs_error = abs(mc_result - analytical_result)
        rel_error = abs_error / analytical_result * 100
        
        monte_carlo_results.append({
            'n_points': n_points,
            'result': mc_result,
            'absolute_error': abs_error,
            'relative_error': rel_error
        })
    
    return {
        'analytical': analytical_result,
        'scipy': {
            'result': scipy_result,
            'error': scipy_error,
            'relative_error': abs(scipy_result - analytical_result) / analytical_result * 100
        },
        'monte_carlo': monte_carlo_results
    }
