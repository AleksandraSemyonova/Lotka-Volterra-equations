#!/usr/bin/env python3
"""
Точка входа для команды lve.
Запускается через entry_points в setup.py.
"""

import argparse
import lve


def print_banner():
    """Выводит баннер программы."""
    print()
    print("+" + lve.SEPARATOR_LONG + "+")
    print("|     КУРСОВАЯ РАБОТА: МОДЕЛЬ ЛОТКИ-ВОЛЬТЕРРА            |")
    print("|     Студент Семенова Александра                        |")
    print("+" + lve.SEPARATOR_LONG + "+")
    print()


def print_params(params):
    """Выводит параметры модели."""
    print()
    print("НАЧАЛЬНЫЕ УСЛОВИЯ:")
    print("  α=%.2f, β=%.2f, δ=%.3f, γ=%.2f" % (
        params['alpha'], params['beta'], params['delta'], params['gamma']
    ))
    print("  x₀=%.1f, y₀=%.1f, t_max=%.1f, dt=%.3f" % (
        params['x0'], params['y0'], params['t_max'], params['dt']
    ))


def print_analysis(params):
    """Выводит точки равновесия."""
    equilibria = lve.find_equilibrium_points(
        params['alpha'], params['beta'], params['delta'], params['gamma']
    )
    print()
    print("ТОЧКИ РАВНОВЕСИЯ:")
    print(lve.SEPARATOR_SHORT)
    for i, eq in enumerate(equilibria, 1):
        print("  %d. (%.4f, %.4f)" % (i, eq[0], eq[1]))
    print(lve.SEPARATOR_SHORT)


def run_single_case(case, index=0):
    """Запускает один случай: решение, анализ, графики."""
    name = case.get('name', 'Case_%d' % index)
    params = case['params']

    print()
    print(lve.SEPARATOR_HASH)
    print("# СЛУЧАЙ:", name)
    print("# Описание:", case.get('description', 'N/A'))
    print(lve.SEPARATOR_HASH)

    try:
        validated_params = lve.validate_parameters(params)
    except lve.ValidationError as e:
        print("[ОШИБКА ВАЛИДАЦИИ]", e)
        return None

    print_params(validated_params)

    print()
    print("[РЕШЕНИЕ СИСТЕМЫ ОДУ...]")
    t, x, y = lve.solve_lotka_volterra(
        alpha=validated_params['alpha'],
        beta=validated_params['beta'],
        delta=validated_params['delta'],
        gamma=validated_params['gamma'],
        x0=validated_params['x0'],
        y0=validated_params['y0'],
        t_max=validated_params['t_max'],
        dt=validated_params['dt']
    )
    print("  Получено %d точек интегрирования." % len(t))

    print_analysis(validated_params)

    equilibria = lve.find_equilibrium_points(
        validated_params['alpha'], validated_params['beta'],
        validated_params['delta'], validated_params['gamma']
    )

    lve.plot_population_dynamics(
        t, x, y,
        title="Динамика популяций: " + name,
        save_path=None,
        show_plot=True
    )

    lve.plot_phase_portrait(
        x, y,
        equilibrium_points=equilibria,
        title="Фазовый портрет: " + name,
        save_path=None,
        show_plot=True
    )

    return (name, t, x, y)


def run_all_cases():
    """Запускает все случаи из tests/test_cases.json."""
    cases = lve.get_all_cases()
    print()
    print("Запуск %d случаев..." % len(cases))
    print()

    results = []
    for i, case in enumerate(cases):
        result = run_single_case(case, index=i)
        if result:
            results.append(result)

    if results:
        lve.plot_multiple_cases(results, save_path=None, show_plot=True)


def interactive_mode():
    """Запускает интерактивный режим ввода параметров."""
    print()
    print("=== ИНТЕРАКТИВНЫЙ РЕЖИМ ===")
    print()
    print("Введите параметры модели.")
    print("Нажмите Enter, чтобы оставить значение по умолчанию.")
    print()

    defaults = lve.get_default_params()

    param_info = [
        ('alpha', 'α (скорость роста жертв)', defaults['alpha']),
        ('beta',  'β (скорость поедания жертв)', defaults['beta']),
        ('delta', 'δ (эффективность хищничества)', defaults['delta']),
        ('gamma', 'γ (смертность хищников)', defaults['gamma']),
        ('x0',    'x₀ (начальная популяция жертв)', defaults['x0']),
        ('y0',    'y₀ (начальная популяция хищников)', defaults['y0']),
        ('t_max', 't_max (время моделирования)', defaults['t_max']),
        ('dt',    'dt (шаг интегрирования)', defaults['dt']),
    ]

    user_params = {}
    for key, prompt, default in param_info:
        raw = input("  %s [%s]: " % (prompt, default)).strip()
        user_params[key] = default if raw == '' else raw

    case = {
        'name': 'Пользовательский случай',
        'description': 'Параметры, введённые пользователем.',
        'params': user_params
    }

    run_single_case(case, index=lve.USER_CASE_INDEX)


if __name__ == '__main__':
    print_banner()

    parser = argparse.ArgumentParser(
        description="Курсовая работа: Модель Лотки-Вольтерра (Вариант №15)"
    )
    parser.add_argument('--case', '-c', type=int, default=None,
                        help='Индекс случая (начиная с 0)')
    parser.add_argument('--case-name', type=str, default=None,
                        help='Название случая')
    parser.add_argument('--list-cases', action='store_true',
                        help='Показать список случаев')
    parser.add_argument('--interactive', '-i', action='store_true',
                        help='Интерактивный режим')

    args = parser.parse_args()

    try:
        lve.check_matplotlib()
    except ImportError as e:
        print("[КРИТИЧЕСКАЯ ОШИБКА]", e)
        exit(1)

    # Режим: список случаев
    if args.list_cases:
        cases = lve.get_all_cases()
        print()
        print("ДОСТУПНЫЕ СЛУЧАИ (%d шт.):" % len(cases))
        print(lve.SEPARATOR_SHORT)
        for i, c in enumerate(cases):
            print("  [%d] %s" % (i, c['name']))
            print("      %s" % c['description'])
        exit(0)

    # Режим: интерактивный
    if args.interactive:
        interactive_mode()
        exit(0)

    # Режим: по индексу
    if args.case is not None:
        cases = lve.get_all_cases()
        if 0 <= args.case < len(cases):
            run_single_case(cases[args.case], index=args.case)
        else:
            print("[ОШИБКА] Индекс %d вне диапазона [0, %d]" % (
                args.case, len(cases) - 1))
            exit(1)
        exit(0)

    # Режим: по имени
    if args.case_name:
        try:
            case = lve.get_case_by_name(args.case_name)
            run_single_case(case, index=0)
        except KeyError as e:
            print("[ОШИБКА]", e)
            exit(1)
        exit(0)

    # По умолчанию: все случаи
    run_all_cases()

    print()
    print(lve.SEPARATOR_LONG)
    print("МОДЕЛИРОВАНИЕ ЗАВЕРШЕНО!")
    print(lve.SEPARATOR_LONG)



