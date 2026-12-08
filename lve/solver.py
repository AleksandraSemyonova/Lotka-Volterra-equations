#!/usr/bin/env python3

"""
МОДУЛЬ 2: Численное решение системы ОДУ Лотки-Вольтерра
методом Рунге-Кутты 4-го порядка.
"""

import math
from typing import List, Tuple, Callable

from lve.constants import (
    RK_HALF, RK_DIVISOR, RK_MULTIPLIER,
    POPULATION_THRESHOLD, DISCRIMINANT_THRESHOLD, IMAGINARY_THRESHOLD,
    ZERO_FLOAT, ZERO_INT, ONE, TWO, FOUR, DIVISOR_TWO, NEGATIVE_ONE, MIN_POPULATION
)

def lotka_volterra_rhs(x, y, alpha, beta, delta, gamma):
    """
    Вычисление правых частей системы ОДУ Лотки-Вольтерра.

    Система уравнений:
        dx/dt = alpha * x - beta * x * y
        dy/dt = delta * x * y - gamma * y

    Args:
        x: Текущая популяция жертв.
        y: Текущая популяция хищников.
        alpha: Скорость роста жертв.
        beta: Коэффициент поедания жертв хищниками.
        delta: Коэффициент прироста хищников за счёт поедания.
        gamma: Скорость естественной смертности хищников.

    Returns:
        Tuple[float, float]: Кортеж (dx_dt, dy_dt) — производные популяций по времени.
    """
    dx_dt = alpha * x - beta * x * y
    dy_dt = delta * x * y - gamma * y
    return dx_dt, dy_dt


def runge_kutta_step(x, y, dt, rhs_func):
    """
    Один шаг метода Рунге-Кутты 4-го порядка.

    Args:
        x: Текущее значение x.
        y: Текущее значение y.
        dt: Шаг интегрирования.
        rhs_func: Функция, возвращающая (dx/dt, dy/dt) для данных (x, y).

    Returns:
        Tuple[float, float]: Новые значения (x_next, y_next).
    """
    k1_x, k1_y = rhs_func(x, y)
    k2_x, k2_y = rhs_func(x + RK_HALF * dt * k1_x, y + RK_HALF * dt * k1_y)
    k3_x, k3_y = rhs_func(x + RK_HALF * dt * k2_x, y + RK_HALF * dt * k2_y)
    k4_x, k4_y = rhs_func(x + dt * k3_x, y + dt * k3_y)

    x_next = x + (dt / RK_DIVISOR) * (k1_x + RK_MULTIPLIER * k2_x + RK_MULTIPLIER * k3_x + k4_x)
    y_next = y + (dt / RK_DIVISOR) * (k1_y + RK_MULTIPLIER * k2_y + RK_MULTIPLIER * k3_y + k4_y)

    x_next = max(MIN_POPULATION, x_next)
    y_next = max(MIN_POPULATION, y_next)

    return x_next, y_next


def solve_lotka_volterra(alpha, beta, delta, gamma, x0, y0, t_max, dt):
    """
    Численное решение системы ОДУ Лотки-Вольтерра методом Рунге-Кутты 4-го порядка.

    Args:
        alpha: Скорость роста жертв.
        beta: Коэффициент поедания.
        delta: Коэффициент эффективности хищничества.
        gamma: Скорость смертности хищников.
        x0: Начальная популяция жертв.
        y0: Начальная популяция хищников.
        t_max: Максимальное время моделирования.
        dt: Шаг интегрирования.

    Returns:
        Tuple[List[float], List[float], List[float]]: Кортеж (t_list, x_list, y_list)
            — списки значений времени, популяций жертв и хищников.

    Raises:
        ValueError: Если dt или t_max не положительны.
    """
    if dt <= ZERO_INT or t_max <= ZERO_INT:
        raise ValueError("dt и t_max должны быть положительными.")

    num_steps = int(math.ceil(t_max / dt))

    t_list = [ZERO_FLOAT] * (num_steps + ONE)
    x_list = [ZERO_FLOAT] * (num_steps + ONE)
    y_list = [ZERO_FLOAT] * (num_steps + ONE)

    x_list[ZERO_INT] = x0
    y_list[ZERO_INT] = y0

    def rhs(x_val, y_val):
        return lotka_volterra_rhs(x_val, y_val, alpha, beta, delta, gamma)

    current_x = x0
    current_y = y0

    for i in range(ONE, num_steps + ONE):
        current_t = i * dt
        current_x, current_y = runge_kutta_step(current_x, current_y, dt, rhs)

        t_list[i] = current_t
        x_list[i] = current_x
        y_list[i] = current_y

        if current_x < POPULATION_THRESHOLD and current_y < POPULATION_THRESHOLD:
            for j in range(i + ONE, num_steps + ONE):
                t_list[j] = j * dt
                x_list[j] = ZERO_FLOAT
                y_list[j] = ZERO_FLOAT
            break

    return t_list, x_list, y_list


def find_equilibrium_points(alpha, beta, delta, gamma):
    """
    Нахождение точек равновесия системы Лотки-Вольтерра.

    Точки равновесия:
        1. (0, 0) — вымирание обоих видов.
        2. (gamma/delta, alpha/beta) — коэволюционное равновесие.

    Args:
        alpha: Скорость роста жертв.
        beta: Коэффициент поедания.
        delta: Коэффициент эффективности хищничества.
        gamma: Скорость смертности хищников.

    Returns:
        List[Tuple[float, float]]: Список кортежей (x_eq, y_eq) — координаты точек равновесия.
    """
    points = [(ZERO_FLOAT, ZERO_FLOAT)]

    if delta != ZERO_INT and beta != ZERO_INT:
        x_eq = gamma / delta
        y_eq = alpha / beta
        points.append((x_eq, y_eq))

    return points


def analyze_stability(equilibrium, alpha, beta, delta, gamma):
    """
    Анализ устойчивости точки равновесия через собственные значения матрицы Якоби.

    Матрица Якоби для системы Лотки-Вольтерра:
        J = [[alpha - beta*y,   -beta*x ],
             [delta*y,          delta*x - gamma]]

    Args:
        equilibrium: Кортеж (x_eq, y_eq) — координаты точки равновесия.
        alpha: Скорость роста жертв.
        beta: Коэффициент поедания.
        delta: Коэффициент эффективности хищничества.
        gamma: Скорость смертности хищников.

    Returns:
        dict: Словарь с ключами:
            - 'equilibrium': Tuple[float, float] — точка равновесия.
            - 'trace': float — след матрицы Якоби.
            - 'determinant': float — определитель матрицы Якоби.
            - 'discriminant': float — дискриминант характеристического уравнения.
            - 'eigenvalues': List[Tuple[float, float]] — собственные значения (real, imag).
            - 'stability_type': str — тип устойчивости.
    """
    x_eq, y_eq = equilibrium

    a11 = alpha - beta * y_eq
    a12 = -beta * x_eq
    a21 = delta * y_eq
    a22 = delta * x_eq - gamma

    trace = a11 + a22
    det = a11 * a22 - a12 * a21
    discriminant = trace ** TWO - FOUR * det

    result = {
        'equilibrium': equilibrium,
        'trace': trace,
        'determinant': det,
        'discriminant': discriminant,
        'eigenvalues': [],
        'stability_type': 'unknown'
    }

    if abs(discriminant) < DISCRIMINANT_THRESHOLD:
        lam = trace / DIVISOR_TWO
        result['eigenvalues'] = [(lam, ZERO_FLOAT)]
        if lam < ZERO_INT:
            result['stability_type'] = 'stable_node_degenerate'
        elif lam > ZERO_INT:
            result['stability_type'] = 'unstable_node_degenerate'
        else:
            result['stability_type'] = 'center_degenerate'
    elif discriminant > ZERO_INT:
        sqrt_disc = math.sqrt(discriminant)
        lam1 = (trace + sqrt_disc) / DIVISOR_TWO
        lam2 = (trace - sqrt_disc) / DIVISOR_TWO
        result['eigenvalues'] = [(lam1, ZERO_FLOAT), (lam2, ZERO_FLOAT)]

        if lam1 < ZERO_INT and lam2 < ZERO_INT:
            result['stability_type'] = 'stable_node'
        elif lam1 > ZERO_INT and lam2 > ZERO_INT:
            result['stability_type'] = 'unstable_node'
        else:
            result['stability_type'] = 'saddle_point'
    else:
        real_part = trace / DIVISOR_TWO
        imag_part = math.sqrt(NEGATIVE_ONE * discriminant) / DIVISOR_TWO
        result['eigenvalues'] = [(real_part, imag_part), (real_part, NEGATIVE_ONE * imag_part)]

        if abs(real_part) < IMAGINARY_THRESHOLD:
            result['stability_type'] = 'center'
        elif real_part < ZERO_INT:
            result['stability_type'] = 'stable_focus'
        else:
            result['stability_type'] = 'unstable_focus'

    return result

if __name__ == '__main__':
    alpha, beta, delta, gamma = 1.0, 0.1, 0.075, 1.5
    x0, y0, t_max, dt = 10.0, 5.0, 50.0, 0.01
    
    t, x, y = solve_lotka_volterra(alpha, beta, delta, gamma, x0, y0, t_max, dt)
    print("Решение: %d точек" % len(t))
    
    equilibria = find_equilibrium_points(alpha, beta, delta, gamma)
    print("Точки равновесия:", equilibria)
    
    for eq in equilibria:
        stability = analyze_stability(eq, alpha, beta, delta, gamma)
        print("Устойчивость %s: %s" % (eq, stability['stability_type']))


